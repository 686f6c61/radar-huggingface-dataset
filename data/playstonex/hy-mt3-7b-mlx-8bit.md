# playstonex/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una conversión a formato MLX, cuantizada a 8 bits, del modelo de traducción multilingüe tencent/Hy-MT3-7B, desarrollado por Tencent y publicado originalmente el 24 de noviembre de 2026. Esta versión concreta la publica playstonex (NetProjects / Internet Projects Ltd), no afiliada a Tencent, y está pensada para ejecutar el modelo en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer denso de 32 capas y 7.500 millones de parámetros, especializado en traducción automática entre aproximadamente 100 idiomas y dialectos.

El modelo resuelve el problema de la traducción multilingüe de alta calidad en local: frente a la generación anterior Hy-MT2, Tencent reporta un 43 % menos de errores de traducción, un 74 % menos de omisiones o adiciones y un 40 % menos de errores de seguimiento de instrucciones. La familia Hy-MT3 se lanzó en tres tamaños (1.8B, 7B y 30B-A3B); esta ficha cubre el tamaño intermedio, denso, cuantizado a 8 bits con cuantización afín y grupo de 64, con un peso de repositorio de 8,0 GB.

Su relevancia actual radica en que permite desplegar un traductor multilingüe de calidad en portátiles y equipos de sobremesa con chip Apple (M-series) sin GPU dedicada, manteniendo una fidelidad muy alta respecto al modelo en bf16 (99,5 % de coincidencia en el siguiente token, según las pruebas del autor de la conversión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (hunyuan_v1_dense) |
| Parametros totales | 7.504.568.320 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entradas de hasta ~8K tokens; hasta 4.096 tokens nuevos de salida (recomendación de Tencent) |
| Tipos de cuantizacion | 8 bits afín (affine), grupo de 64; existen builds de 4 y 6 bits del mismo autor |
| Idiomas soportados | ~100 idiomas y dialectos (no se detalla la lista completa en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32 capas con 7.500 millones de parámetros, identificado en los tags como arquitectura hunyuan_v1_dense. Esta conversión no reentrena el modelo: parte de la revisión f83bea8 de tencent/Hy-MT3-7B y aplica cuantización de 8 bits con mlx-lm (cuantización afín, grupo de 64), generando pesos en formato MLX safetensors de 8,0 GB. El autor verificó que todos los ficheros de la revisión original coinciden con los hashes SHA-256 del Hub.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original de Tencent remite al informe técnico (arXiv 2611.27673) para los resultados completos. La familia Hy-MT3 amplía la cobertura de Hy-MT2: añade cinco lenguas y dialectos minoritarios chinos y 64 idiomas nuevos (griego, rumano, húngaro, lenguas nórdicas y bálticas, entre otros), además de los 33 idiomas de la generación anterior.

## Capacidades

- Traducción automática multilingüe entre aproximadamente 100 idiomas y dialectos, incluyendo lenguas minoritarias chinas y europeas de reciente incorporación.
- Traducción con instrucciones de estilo y terminología: plantillas para listas de términos ("`term` translates to `translation`"), estilo requerido y preferencias personales.
- Traducción preservando delimitadores y datos estructurados (JSON, XML).
- Seguimiento de instrucciones de formato: puede limitarse a emitir solo el resultado traducido sin explicaciones adicionales.
- Capacidad multilingüe de entrada y salida (traducción bidireccional, p. ej. griego y chino a inglés).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el modelo está orientado a traducción.

## Casos de uso

- Traducción de documentación técnica en local: un desarrollador puede traducir READMEs, guías y notas de versión a decenas de idiomas desde un Mac con 16 GB de memoria, sin enviar contenido a servicios en la nube.
- Localización de productos de software: el soporte de plantillas de terminología y de preservación de JSON/XML permite traducir ficheros de recursos y cadenas de interfaz manteniendo claves y estructura intactas.
- Traducción de correspondencia y textos corporativos: con instrucciones de estilo y preferencias, el modelo adapta el registro (formal/informal) y respeta glosarios internos de la empresa.
- Atención al cliente multilingüe: integrado mediante el servidor compatible con OpenAI (`mlx_lm.server`), puede traducir mensajes entrantes y salientes en conversaciones multi-turno dentro de la ventana de ~8K tokens de entrada.
- Subtitulado y traducción de contenido audiovisual: la generación de hasta 4.096 tokens por pasada permite traducir bloques de subtítulos o transcripciones largas de forma segmentada.
- Investigación lingüística y evaluación de traducción: al ser Apache-2.0 y ejecutable en local, sirve como línea base reproducible para comparar calidad entre idiomas y dialectos minoritarios.
- Traducción de datos estructurados en pipelines ETL: la preservación de delimitadores y formatos JSON/XML facilita integrar la traducción como paso dentro de procesos automatizados de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). La model card de la conversión sí aporta pruebas de fidelidad de la cuantización frente al modelo en bf16:

| Build | Tamano | Mismo siguiente token que bf16 | Prueba de traduccion | Memoria Mac sugerida |
|---|---|---|---|---|
| 6 bits | 6,1 GB | 100,0 % | 10/10 | 16 GB+ |
| 8 bits (esta build) | 8,0 GB | 99,5 % | 10/10 | 16 GB+ |
| 4 bits | 4,2 GB | 97,7 % | 10/10 | 16 GB+ |

Las pruebas se realizaron en un MacBook Pro M5 Max (128 GB) con mlx-lm 0.32.2 el 24 de noviembre de 2026, comparando el siguiente token más probable en 217 posiciones generadas sobre 10 prompts (griego, chino, japonés, alemán, francés, español, árabe y ruso, y de griego y chino a inglés). Tencent reporta, frente a Hy-MT2, un 43 % menos de errores de traducción, un 74 % menos de omisiones o adiciones y un 40 % menos de errores de seguimiento de instrucciones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,0 GB de pesos; el autor sugiere un Mac con 16 GB o más para esta build de 8 bits (deja margen para macOS y prompts largos; los documentos largos requieren más memoria).
- GPU recomendadas: Apple Silicon (M-series). Las pruebas se hicieron en un MacBook Pro M5 Max de 128 GB; no se documenta soporte para GPU NVIDIA en esta build.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 16 GB o superior; para 8 GB de RAM existe la build de 1.8B (8 bits, 1,9 GB) o la de 7B en 4 bits (4,2 GB).
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python), servidor compatible con OpenAI mediante `mlx_lm.server`; requiere mlx-lm >= 0.32.2. No aplica vLLM, llama.cpp ni TGI en este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-8bit (esta ficha) | 7,5B denso | ~8K entrada / 4K salida | Traduccion multilingue, Apple Silicon | Apache-2.0 | Hugging Face (MLX) |
| Hy-MT3-7B-MLX-6bit | 7,5B denso | ~8K entrada / 4K salida | Traduccion multilingue, Apple Silicon | Apache-2.0 | Hugging Face (MLX); recomendada por el autor |
| Hy-MT3-7B-MLX-4bit | 7,5B denso | ~8K entrada / 4K salida | Traduccion multilingue, Apple Silicon | Apache-2.0 | Hugging Face (MLX); menor huella (4,2 GB) |
| Hy-MT3-30B-A3B-MLX-8bit | 30B MoE (A3B) | ~8K entrada / 4K salida | Traduccion multilingue, gama alta | Apache-2.0 | Hugging Face (MLX); requiere 64 GB+ |

No se dispone de datos de rendimiento comparativo con modelos de traducción de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de traducción, puede heredar sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinación y de omisiones o adiciones: aunque Tencent reporta mejoras notables frente a Hy-MT2, persisten errores; conviene revisar traducciones en contextos críticos (legal, médico, financiero).
- Limitaciones de contexto: entradas de hasta ~8K tokens y hasta 4.096 tokens nuevos de salida; documentos más largos deben segmentarse.
- Cobertura de idiomas: se anuncia ~100 idiomas y dialectos, pero la lista completa no está disponible en la información proporcionada; la calidad puede variar entre pares de idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse el fichero LICENSE.txt de Tencent sin modificar y citar el trabajo original; esta conversión no está afiliada a Tencent.
- Caveat de producción: es una cuantización de 8 bits con un 99,5 % de coincidencia con bf16 en la prueba del autor; para máxima fidelidad en dominios sensibles puede preferirse el modelo original en bf16 o la build de 6 bits, que el autor marca como recomendada.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a GPU NVIDIA sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/playstonex/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Informe técnico: arXiv 2611.27673
- Build de 6 bits (recomendada por el autor): https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build de 1.8B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Build de 1.8B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build de 30B-A3B en 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 30B-A3B en 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 30B-A3B en 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Otros builds MLX de NetProjects: https://huggingface.co/netprojects
- Sitio del autor de la conversión: https://netprojects.com
