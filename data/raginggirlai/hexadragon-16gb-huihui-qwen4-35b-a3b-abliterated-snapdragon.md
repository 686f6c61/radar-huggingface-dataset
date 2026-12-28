# RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon

## Resumen

HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon es una cuantizacion GGUF de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, un modelo MoE de Qwen4 de 35B de parametros totales con unos 3B activos, en su variante "abliterated" (sin mecanismos de rechazo). El trabajo de RagingGirlAI se limita a la compresion: ha aplicado una receta generada mediante auto-mejora recursiva (RSI) a partir de su build RSI16-486 del modelo Chiseled, con el objetivo de que un modelo de gran tamano quepa en equipos de 16 GB de memoria.

El paquete esta pensado para Snapdragon X con Linux y ARM64, pero los ficheros son GGUF estandar compatibles con llama.cpp (build b13489 o superior) en cualquier plataforma. Incluye un proyector de vision Q8_0 (0,6 GB) para entrada de imagen y texto, y un modelo borrador (0,2 GB) para su motor propio. El modelo principal ocupa 11,6 GB en cuantizacion IQ2_S y se acompana de una tabla de n-gramas de 11,5 GB que debe permanecer en SSD, no en RAM.

Su relevancia radica en la combinacion de tres factores poco habituales: un MoE de Qwen4 de 35B en apenas 11,6 GB, soporte multimodal via proyector de vision y una licencia Apache 2.0 con pesos abiertos. La contrapartida es una cuantizacion agresiva a 2 bits y la ausencia de cualquier salvaguarda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), con proyector de vision separado (mmproj) |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (nombre comercial 35B-A3B; discrepancia no aclarada en el repo) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B; no se detalla en el repo) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server -c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | IQ2_S para el modelo principal, Q8_0 para el proyector de vision, 2,0 bits para el borrador |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) en dos shards; formato .hd16 para el modelo borrador del motor propio |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 MoE del que no se detallan en el repositorio el numero de tokens de entrenamiento, la composicion del dataset ni las fases de postentrenamiento. La variante de huihui-ai es "abliterated": se eliminan direcciones de activacion asociadas al rechazo para producir un modelo sin censura, procedimiento habitual en la comunidad huihui-ai. No hay informacion disponible sobre si hubo RLHF, DPO u otro ajuste posterior.

La aportacion de este repositorio es puramente de cuantizacion. La receta IQ2_S aplicada proviene de un proceso de auto-mejora recursiva (RSI16-486) en el que un agente construye una version, la mide y genera la siguiente, calibrado originalmente sobre Qwen4-35B-A3B Chiseled. El paquete separa el modelo principal (11,6 GB) de una tabla de n-gramas (11,5 GB) que llama.cpp carga de forma perezosa con `--lazy-mode on`, y anade un modelo borrador de 0,2 GB para decodificacion especulativa dentro de su motor propio (HexaDragon-16GB, escrito en Rust, que usa CPU y NPU de Snapdragon X).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal imagen-texto mediante el proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf`.
- Decodificacion especulativa con el borrador `mtp-HexaDragon-Qwen4-35B-A3B-Chiseled-2.0-bits.hd16` en el motor HexaDragon (solo v2 lee el GGUF).
- Carga perezosa de la tabla de n-gramas desde SSD para reducir la huella en RAM.
- Ejecucion en CPU y NPU de Snapdragon X bajo Linux/ARM64 con el motor propio.
- Sin salvaguardas ni filtros de rechazo por la variante abliterated.
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible en la informacion facilitada.

## Casos de uso

- Asistente local en portatiles Snapdragon X con 16 GB de RAM: con 3,1 GB fijos medidos en Linux y el resto desde SSD, se puede servir un MoE de 35B sin GPU dedicada mediante `llama-server --lazy-mode on`.
- Analisis de imagenes en el borde: el proyector mmproj de 0,6 GB permite describir capturas, documentos escaneados o fotografias en local sin enviar datos a la nube.
- Desarrollo sobre ARM64 Linux (Omarchy u otras distribuciones): el motor en Rust sirve HTTP compatible con llama.cpp y aprovecha la NPU de Snapdragon X.
- Inferencia de bajo presupuesto de VRAM en x86: los GGUF son estandar, por lo que el modelo puede cargarse en llama.cpp en un PC con 16 GB de RAM y GPU integrada o RTX 3060 12 GB.
- Investigacion sobre cuantizacion extrema a 2 bits: sirve como referencia reproducible de una receta RSI (build RSI16-486) aplicada a un MoE de gran tamano.
- Aplicaciones que requieren generacion sin filtros de rechazo en dominio tecnico (redaccion, analisis de contenido sensible), siempre con revision humana por la ausencia de salvaguardas.
- Experimentos de decodificacion especulativa con modelo borrador propio en el motor HexaDragon v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM: 3,1 GB fijos medidos bajo Linux; el fichero principal (11,6 GB) se mantiene en RAM en la medida en que haya espacio; la tabla de n-gramas (11,5 GB) permanece en SSD con `--lazy-mode on`. La repo indica objetivo de 16 GB de memoria total.
- GPU recomendadas: no hay requisitos de GPU; el motor propio usa CPU + NPU de Snapdragon X. Con llama.cpp son validas GPUs consumer de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) si se quieren cargar shards en VRAM.
- Compatibilidad consumer: si, en equipos Snapdragon X con 16 GB y en cualquier portatil/desktop de 16 GB via llama.cpp (la velocidad dependera del SSD por la carga perezosa).
- Despliegue: `llama-server` (build b13489 o superior), motor HexaDragon `engine-omarchy-v2` (x86_64 no aplica; ARM64 Linux), no compatible con `engine-omarchy-v1` que usa formato propio; la carpeta `engine-windows` esta vacia.
- Latencia y throughput: no disponible (solo se indica que el borrador "hace la escritura mas rapida").
- Comando de referencia: `llama-server -m HexaDragon-...-00001-of-00002.gguf --mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf -c 32768 --lazy-mode on`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated | 35B-A3B (55,5B en metadatos) | 32.768 (ejemplo) | IQ2_S (~11,6 GB) + n-gramas | Apache 2.0 | Multimodal (mmproj), abliterated, motor propio para Snapdragon |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B-A3B | no disponible | pesos completos | Apache 2.0 (segun base) | Modelo base sin cuantizar; requiere mucho mas memoria |
| RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated | 35B-A3B | no disponible | mayor precision que 16GB | Apache 2.0 | Misma familia, para 32 GB de memoria |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | no disponible | no disponible en la informacion | Version con guardas; el repo no aporta datos comparativos |

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo: el propio autor advierte que las respuestas pueden ser erroneas, ofensivas o daninas y no hay salvaguardas.
- La cuantizacion IQ2_S (2 bits) degrada la calidad respecto al modelo base; se aplico una receta calibrada sobre otro modelo (Chiseled) y solo se valido brevemente, sin mediciones completas para este fichero concreto.
- La tabla de n-gramas pesa casi tanto como el modelo (11,5 GB); si se carga en RAM se supera el objetivo de 16 GB.
- El rendimiento depende del SSD por la carga perezosa: secciones que no estan en RAM se leen del disco con mayor latencia.
- Solo ingles y chino: sin soporte declarado de espanol.
- No hay benchmarks publicados; no se puede garantizar la calidad frente al modelo base en tareas concretas.
- El motor HexaDragon esta orientado a Snapdragon X con Linux; la version para Windows esta vacia. En otras plataformas la unica via conocida es llama.cpp.
- Los metadatos del Hub indican 55,5B parametros frente al nombre 35B-A3B: conviene verificar el reparto real antes de planificar memoria.
- Licencia Apache 2.0 del repositorio; las condiciones del modelo base huihui-ai y de Qwen4 deberian revisarse aparte (créditos en NOTICE).
- No hay informacion sobre tool calling, agentes ni modo de razonamiento; asumir que no estan garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Autor base: https://huggingface.co/huihui-ai
- Variante de 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon
- Chiseled (origen de la receta RSI): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/LICENSE
- Avisos y creditos: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/NOTICE
- Motor v2 (lee GGUF): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/tree/main/engine-omarchy-v2
- Guia de arranque del motor v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/blob/main/engine-omarchy-v2/README.md
- Motor v1 (formato propio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/tree/main/engine-omarchy-v1
- Motor para Windows (vacio): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/tree/main/engine-windows
- Discusiones: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Huihui-Qwen4-35B-A3B-abliterated-Snapdragon/discussions
- Omarchy (entorno Linux mencionado): https://omarchy.org
