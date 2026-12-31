# yossssi/CatalystScan-Qwen3.5-9B-SEC-LoRA-C3

## Resumen

CatalystScan-Qwen3.5-9B-SEC-LoRA-C3 es un adaptador LoRA (PEFT) publicado por el usuario yossssi sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es extraer eventos estructurados de tipo "corporate action" (acciones corporativas) a partir de fragmentos de informes SEC en ingles, devolviendo JSON conforme a un contrato de esquema estricto denominado V6, junto con la fase del ciclo de vida del evento y citas textuales a nivel de clausula.

El adaptador se distribuye como pesos PEFT (r=32, alpha=64) en safetensors, con un peso de repositorio de 0,3 GB, y cubre siete familias de eventos: adquisiciones y fusiones, dividendos, splits directos e inversos, cambios en acciones autorizadas, recompras de acciones y exclusión de cotizacion. La ventana de trabajo es de hasta 7.168 tokens de prompt mas 1.024 tokens generados por fragmento, y esta orientado a la extraccion de informacion con salida validable mediante un validador estructural incluido.

Es relevante porque propone una alternativa autoalojada y con licencia Apache-2.0 frente a APIs cerradas para extraccion financiera estructurada, y porque separa explicitamente los cierres de eventos recien comunicados del contexto historico, ademas de admitir varios eventos de la misma familia en una misma ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B; r=32, alpha=64 |
| Parametros totales | No disponible (modelo base 9B; pesos del adaptador no cuantificados en la informacion) |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | No disponible como limite de modelo; presupuesto operativo de 7.168 tokens de prompt + hasta 1.024 tokens generados por ventana |
| Tipos de cuantizacion | No disponible en el adaptador; requiere backbone cargado en BF16 para la ejecucion de referencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos base de Qwen distribuidos por separado tambien bajo Apache-2.0) |
| Formato de pesos | Safetensors (PEFT/LoRA); libreria peft |
| Modelo base | Qwen/Qwen3.5-9B (rev fijada c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Pipeline | text-generation |
| Tamano del repositorio | 0,3 GB |
| Modo de pensamiento | Deshabilitado por el cargador de ejemplo (se desactiva el "thinking mode") |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre el backbone de texto de Qwen/Qwen3.5-9B, sin componentes de vision. La ejecucion de referencia se realizo sobre GPU A100 con FlashAttention 2 y atencion lineal acelerada; el script de ejemplo usa SDPA por portabilidad y desactiva el modo de pensamiento del modelo base. El cargador selecciona el backbone de texto, mapea las claves del modelo de lenguaje upstream y verifica que el adaptador cargado coincide con la huella (fingerprint) de evaluacion.

La informacion disponible menciona el uso de DPO entre las etiquetas del repositorio, pero no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni otros metodos de alineacion (RLHF, SFT) mas alla de eso. Tampoco se incluye en el repositorio corpus de entrenamiento, documentos de validacion ni estado del optimizador. El contrato de salida V6 define las familias de eventos, la fase de ciclo de vida y las anclas de identidad (identidad de clausula, cita textual y numero de ocurrencia).

## Capacidades

- Extraccion de eventos de accion corporativa en JSON estructurado conforme al contrato V6, con fase de ciclo de vida por evento.
- Citacion a nivel de clausula mediante identificadores `[S###.C###]` y citas textuales exactas con numero de ocurrencia.
- Separacion entre eventos recien comunicados y contexto historico de fondo.
- Soporte de multiples eventos dentro de una misma ventana, incluidos varios eventos de la misma familia.
- Siete familias de eventos: adquisiciones y fusiones, dividendos, splits directos e inversos, cambios en acciones autorizadas, recompras de acciones y exclusion de cotizacion.
- Salida en ingles y sobre texto en ingles (unico idioma soportado).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de dividendos para bases de datos de eventos corporativos: el modelo procesa ventanas de informes SEC con marcadores de frase y clausula y devuelve un JSON con la familia DIVIDEND, la fase (por ejemplo APPROVED si el pago esta pendiente) y la cita exacta que respalda el evento, lo que permite mantener trazabilidad documental en un pipeline ETL.
- Deteccion de adquisiciones y fusiones en due diligence: sobre fragmentos de informes pre-segmentados, el adaptador distingue cierres recien comunicados de menciones historicas en antecedentes, algo critico para no duplicar eventos ya registrados en un expediente.
- Monitorizacion de splits directos e inversos y cambios en acciones autorizadas para sistemas de vigilancia de capital: el modelo emite eventos con fase de ciclo de vida, lo que facilita clasificar anuncio, aprobacion y ejecucion.
- Seguimiento de recompras de acciones y exclusiones de cotizacion en alertas internas: al soportar varios eventos de la misma familia por ventana, una unica pasada puede capturar multiples programas de recompra descritos en el mismo texto.
- Validacion estructural automatizada en pipelines de cumplimiento: el validador incluido comprueba estructura JSON, identificadores de clausula y subcadenas de cita; los fallos de validacion pueden dirigirse a revision humana en lugar de descartarse automaticamente.
- Evaluacion de modelos de extraccion financiera en entornos de investigacion: el repositorio incluye el script de benchmark que recalcula las puntuaciones agregadas sin GPU, util para reproducir la comparativa de seleccion de modelo sobre conjuntos archivados.
- Sustitucion de APIs cerradas en despliegues autoalojados: al ser un adaptador Apache-2.0 sobre un backbone de 9B, permite ejecutar la extraccion en infraestructura propia con GPU BF16 sin depender de servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros):

| Benchmark | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| CatalystScan-Qwen3.5-9B-SEC-LoRA-C3 | SEC Corporate Action Extraction (V6 Strict Contract) | Internal 648 Historical SEC Filing Windows (Dev Set), custom | Strict Event-Label Micro F1 | 89,81 |
| CatalystScan-Qwen3.5-9B-SEC-LoRA-C3 | SEC Corporate Action Extraction (V6 Strict Contract) | Internal 648 Historical SEC Filing Windows (Dev Set), custom | Strict Event-Label Precision | 93,12 |
| CatalystScan-Qwen3.5-9B-SEC-LoRA-C3 | SEC Corporate Action Extraction (V6 Strict Contract) | Internal 648 Historical SEC Filing Windows (Dev Set), custom | Strict Event-Label Recall | 86,74 |

Datos adicionales de la model card sobre la misma evaluacion: 636 de 648 salidas estructuralmente validas; 22 de 54 ventanas de familias repetidas completamente acertadas; coincidencia completa de etiquetas de 86 de 138 en ventanas con multiples eventos. En etiquetas sin contrato estricto, el autor indica que Gemini Hydrogen obtiene 94,27 % frente al 90,41 % de C3, mientras que C3 lidera cuando la salida debe cumplir V6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; con backbone de 9B en BF16, el peso del modelo base situa la inferencia en el orden de decenas de GB de VRAM, y el adaptador anade 0,3 GB de repositorio.
- GPU recomendadas: el autor indica una ejecucion de referencia sobre NVIDIA A100 con FlashAttention 2 y atencion lineal acelerada.
- Cabe en consumer GPU: no hay confirmacion en la informacion disponible; el script de ejemplo exige una GPU CUDA con soporte BF16 y VRAM suficiente para el backbone de 9B.
- Opciones de despliegue: carga directa con PyTorch y PEFT mediante el script infer.py; el benchmark puede ejecutarse sin GPU (`python benchmark.py`). Backend de atencion configurable entre SDPA (por defecto) y FlashAttention 2. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI ni exportacion a GGUF en el contenido disponible.
- Versiones de referencia: PyTorch 2.14.1 y CUDA 13.0.
- Latencia y throughput: no disponibles. El autor advierte que el cambio de hardware o de kernels puede alterar las salidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatalystScan-Qwen3.5-9B-SEC-LoRA-C3 | Adaptador LoRA sobre 9B | No disponible; 7.168 tokens de prompt + 1.024 generados por ventana | 89,81 F1 estricto, 93,12 precision, 86,74 recall (dev set interno, no verificado) | Apache-2.0 | Hugging Face, peft |
| Gemini Hydrogen (referencia del autor) | No disponible | No disponible | 94,27 % en etiquetas (sin contrato estricto) | No disponible | API cerrada segun la comparativa del autor |
| Qwen/Qwen3.5-9B sin adaptar | 9B | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face |

La model card solo compara C3 con Gemini Hydrogen en etiquetas no estrictas; no aporta datos de benchmarks de otras alternativas abiertas de extraccion de acciones corporativas. Para cualquier tercer modelo comparable, no disponible.

## Limitaciones y advertencias

- No incluye parser de informes: exige ventanas UTF-8 pre-segmentadas con marcadores `[S###]` y `[S###.C###]`; no hay extraccion de PDF ni segmentacion de informes completos.
- La validacion es estructural, no semantica: el validador comprueba JSON, identificadores de clausula y subcadenas de cita; el respaldo semantico requiere revision humana o sistemas posteriores. Un fallo de validacion debe disparar revision, nunca un negativo automatico.
- Degradacion en ventanas complejas: la coincidencia completa de etiquetas baja a 86 de 138 en ventanas con multiples eventos y a 22 de 54 en ventanas con familias repetidas.
- Evaluacion limitada a conjunto de desarrollo: las puntuaciones proceden de una comparativa en dev set usada para seleccion de modelo sobre salidas almacenadas; no se ha establecido generalizacion en un holdout independiente ni paridad tras exportacion (fusion, GGUF).
- No se han verificado los resultados de benchmarks declarados, que figuran como no verificados en el model-index.
- Solo ingles: el adaptador y el corpus objetivo estan en ingles.
- Solo entrada de texto: el adaptador es text-only; no hay procesamiento de tablas como imagenes ni vision.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al operar sobre informes SEC, cualquier sesgo del corpus regulatorio o del backbone Qwen puede transmitirse.
- Riesgo de alucinacion: el modelo puede generar citas o identificadores de clausula inconsistentes; la propia dependencia del validador estructural es evidencia de ese riesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, siempre que se cumplan las obligaciones de la licencia y las del backbone Qwen3.5-9B, distribuido separadamente tambien bajo Apache-2.0.
- Sin implicaciones de inversion: la tarea mide solo calidad de extraccion; no proporciona estimacion de impacto de mercado ni de rendimiento de negociacion.
- Cambios de integracion: usar un backend de atencion distinto (SDPA frente a FlashAttention 2) o hardware distinto puede cambiar las salidas; la carga del adaptador se verifica contra la huella de evaluacion.
- Versionado: el repositorio fija una revision concreta del modelo base; usar otra revision puede romper la compatibilidad de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yossssi/CatalystScan-Qwen3.5-9B-SEC-LoRA-C3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Metodologia de evaluacion del autor: BENCHMARK.md dentro del repositorio del adaptador
- Articulos y demos adicionales: no disponibles en la informacion proporcionada
