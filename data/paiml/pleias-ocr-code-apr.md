# paiml/pleias-ocr-code-apr

## Resumen

`paiml/pleias-ocr-code-apr` es un ajuste fino (fine-tune) del modelo OCR `PleIAs/Pleias-OCR` (variante `rec_base`) especializado en reconocimiento de texto sobre capturas de codigo fuente, sesiones de terminal, diagnosticos de compilador e interfaces TUI. Lo publica el usuario `paiml` bajo licencia MIT y esta empaquetado tanto en el formato binario nativo `.apr` v2 como en `model.safetensors` compatible con PyTorch.

El modelo es muy pequeno: 2.802.821 parametros (2,80 M) en precision F32, con un repositorio de aproximadamente 0,1 GB. La arquitectura es un reconocedor CTC (`RecFast` `ir1` con bloques `Conv1dBlock` y una cabeza lineal CTC de 192 a 2595 clases), no un transformer generativo. Su propuesta de valor es el OCR de precision sobre caracteres monospace conflictivos (`->`, `=>`, `::`, comillas invertidas, `0/O`, `1/l/I`), donde el modelo base comete errores frecuentes.

El entrenamiento se realizo integramente en Rust con `apr-cookbook`, sin Python ni PyTorch, y el modelo se distribuye en FP32 (10,70 MiB) e INT8 (2,76 MiB, 3,88 veces mas pequeno). La relevancia actual es doble: por un lado, una mejora medida de 7 a 14 veces en CER/WER sobre codigo respecto al modelo base; por otro, un ejemplo de flujo de trabajo "sovereign AI" en Rust puro para despliegue offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC `RecFast` `ir1` (CNN con bloques `Conv1dBlock`), no transformer |
| Parametros totales | 2.802.821 (2,80 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto con CTC; no hay ventana de contexto de lenguaje) |
| Tipos de cuantizacion | FP32 (`.apr` y safetensors) e INT8 (`.apr`) |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | MIT |
| Formato de pesos | `.apr` v2 (binario nativo de Rust) y `model.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es `pleias_rec_base`, un reconocedor de texto por imagen con decodificacion CTC. El flujo es: un stem `RecFast` `ir1` con `stem_c = 48`, una proyeccion lineal a `d = 192`, diez bloques `Conv1dBlock` con `kernel_size = 9`, `exp = 2` y `se_red = 4` (atencion squeeze-and-excitation), una `LayerNorm` y una cabeza lineal CTC de `192 -> 2595` con blank = 0. El total de parametros es 2.802.836 segun la model card (2.802.821 en los metadatos del Hub).

El ajuste fino se realizo en Rust puro mediante `apr-cookbook`, sin Python, sin PyTorch y sin `unsafe`. La model card no detalla el numero de tokens, la composicion exacta del dataset de entrenamiento ni si se aplico RLHF o DPO (en un modelo CTC estos metodos no aplican de forma estandar). El conjunto de evaluacion se genero sinteticamente con `fontdue`, con lineas de codigo particionadas por hash determinista (`blake3(line)[0] < 51` reservado para evaluacion), lo que implica que las capturas reales de terminal o IDE no forman parte de la suite automatizada de benchmarks. El modelo se distribuye con `vocab.json` de 14,6 KiB y requiere Rust >= 1.89 para la inferencia de referencia.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de imagen a texto sobre codigo fuente en fuentes monospace.
- Lectura de sesiones de terminal, incluyendo modo oscuro (`--dark`) y capturas multilinea (`--multiline`).
- Reconocimiento de diagnosticos de compilador y mensajes de error con caracteres especiales.
- OCR de capturas de interfaces TUI.
- Manejo preciso de caracteres conflictivos: `->`, `=>`, `::`, `()[]{}<>`, comillas invertidas, `0/O`, `1/l/I`.
- Salida en texto plano (`--raw`) o JSON estructurado (`--json`).
- Decodificacion CTC integrada en la libreria `aprender`.
- No dispone de tool calling, razonamiento multi-paso ni modo thinking: es un modelo de vision a texto de proposito especifico.
- Capacidad multilingue limitada al ingles; el rendimiento sobre prosa latina se evaluo solo como control de regresion.

## Casos de uso

- Digitalizacion de capturas de errores de compilador: el modelo convierte una imagen de un mensaje de error (por ejemplo, `error[E0308]: mismatched types`) en texto copiable, con CER del 0,13 % en INT8 sobre codigo monospace, lo que permite indexar y buscar diagnosticos en bases de conocimiento.
- Extraccion de codigo desde capturas de IDE o documentacion tecnica: util para recuperar fragmentos de codigo publicados como imagen en blogs, issues o articulos, manteniendo intactos operadores como `->` o `+=` que otros OCR confunden.
- Procesamiento de registros de terminal en soporte tecnico: a partir de una captura de una sesion de terminal, se obtiene el texto de los comandos y la salida para adjuntarla a un ticket o a un sistema de trazabilidad.
- Automatizacion de QA visual en pipelines de CI/CD: comparar capturas de TUI o de salida de terminal generadas por pruebas contra el texto esperado, usando el modelo como extractor de texto y comparando con exactitud de linea (97,5 % en el split sintetico de codigo).
- Indexacion de documentacion escaneada o renderizada: alimentar un motor de busqueda con el codigo extraido de PDF o imagenes de manuales tecnicos, aprovechando el bajo coste (2,76 MiB en INT8) para ejecutar en entornos sin GPU.
- Despliegue offline en entornos restringidos: al ser Rust puro con binario `.apr` y sin dependencias de Python, encaja en sistemas embebidos, contenedores minimos o entornos air-gapped donde no se permite instalar PyTorch.
- Verificacion de integridad de artefactos en produccion: `apr inspect` permite auditar los pesos antes de desplegarlos, un requisito habitual en cadenas de suministro de software reguladas.

## Benchmarks y rendimiento

Los resultados provienen de `eval_receipt.json` (identico a `receipts/pleias-ocr-code-apr.json`), con `seed = 7000`. Todos los splits son sinteticos (renderizados con `fontdue`); las capturas reales no estan incluidas.

| Split / metrica | `rec_base` original | `pleias-ocr-code-fp32.apr` | `pleias-ocr-code-int8.apr` |
|---|---:|---:|---:|
| CER en codigo (120 lineas, 8 fuentes mono vistas) | 1,43 % | 0,20 % | 0,13 % |
| WER en codigo (120 lineas) | 11,99 % | 1,01 % | 0,84 % |
| Coincidencia exacta de linea (120 lineas) | 72,5 % | 96,7 % | 97,5 % |
| CER en caracteres dificiles (`HARD_CODE_CHARS`) | 5,47 % | 0,81 % | 0,54 % |
| CER con fuentes no vistas (`Courier_New`, `Andale_Mono`, 60 lineas) | 3,81 % | 1,13 % | 1,08 % |
| Coincidencia exacta con fuentes no vistas | 50,0 % | 80,0 % | 80,0 % |
| CER en prosa latina proporcional (32 lineas, 5 fuentes) | 2,01 % | 1,07 % | 1,11 % |
| Tamano del artefacto | 10,71 MiB | 10,70 MiB | 2,76 MiB |

Nota de la model card: en el split de prosa latina, el CER global mejora, pero el `hard_punct_cer` latino empeora de 0,97 % a 1,94 %. Se documenta tambien un caso de fallo concreto: en `error[E0308]...` con comillas invertidas, el modelo produce comillas simples y dobles en lugar de backticks (CER del 6,35 %).

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 (10,70 MiB de pesos) e inferior a 50 MB en INT8 (2,76 MiB). El modelo cabe holgadamente en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (incluso integradas) es suficiente; no se han publicado cifras de latencia o throughput especificas.
- Cabe en cualquier GPU consumer y tambien en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: `aprender` / `apr-cli` (Rust, `cargo install aprender`), ejemplo `pleias_ocr_infer` de `apr-cookbook`, y pesos `model.safetensors` para cargar en PyTorch si se necesita integracion con ese ecosistema. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos y no a reconocedores CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paiml/pleias-ocr-code-apr` | 2,80 M | Imagen (OCR CTC) | CER 0,13 % en codigo sintetico (INT8) | MIT | Hugging Face + `.apr` |
| `PleIAs/Pleias-OCR` (`rec_base`) | 2,80 M | Imagen (OCR CTC) | CER 1,43 % en el mismo split | MIT | Hugging Face |
| Otros OCR de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa documentada es con el modelo base `PleIAs/Pleias-OCR`, del que este ajuste deriva. No se han encontrado en la informacion proporcionada otros modelos comparables de OCR especializado en codigo y terminal.

## Limitaciones y advertencias

- La evaluacion se basa exclusivamente en datos sinteticos renderizados con `fontdue`; no hay validacion publicada sobre capturas reales de terminal o IDE.
- El modelo esta entrenado para fuentes monospace; sobre prosa latina proporcional el `hard_punct_cer` empeora (0,97 % a 1,94 %), por lo que no es adecuado como OCR general.
- Fallo conocido con comillas invertidas en diagnosticos de compilador: sustituye backticks por comillas simples o dobles.
- Solo soporta ingles segun la model card; no hay datos de otros idiomas.
- Riesgo de confusion en caracteres visualmente similares (`0/O`, `1/l/I`) aunque se ha reducido respecto al modelo base.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base `PleIAs/Pleias-OCR` (tambien MIT segun la informacion disponible).
- Requiere Rust >= 1.89 para la ruta de inferencia nativa; no hay soporte documentado en ecosistemas Python de inferencia como vLLM o TGI.
- El repositorio tiene 61 descargas y 0 likes, por lo que el modelo es poco validado por la comunidad.
- El modelo no es generativo: no produce texto libre ni razonamiento, solo transcripcion de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/paiml/pleias-ocr-code-apr
- Modelo base: https://huggingface.co/PleIAs/Pleias-OCR
- Repositorio `aprender` (formato `.apr`): https://github.com/paiml/aprender
- Repositorio `apr-cookbook`: https://github.com/paiml/apr-cookbook
- Recibo de evaluacion: https://github.com/paiml/apr-cookbook/blob/main/receipts/pleias-ocr-code-apr.json
- Demo interactiva: https://interactive.paiml.com/models/pleias-ocr-code/
- Pesos INT8: https://huggingface.co/paiml/pleias-ocr-code-apr/resolve/main/pleias-ocr-code-int8.apr
- Vocabulario: https://huggingface.co/paiml/pleias-ocr-code-apr/resolve/main/vocab.json
