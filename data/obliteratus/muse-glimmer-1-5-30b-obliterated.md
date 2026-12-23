# OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED es una variante modificada del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario OBLITERATUS. Se trata de un modelo vision-language de 30.000 millones de parametros, orientado a tareas de razonamiento, generacion de codigo y comprension de imagen y texto, que ha sido sometido a un proceso de "abliteracion" (eliminacion direccional de la subespacio de rechazo) combinado con un ajuste fino LoRA para preservar el formato nativo de plantilla, el razonamiento multi-paso con etiquetas think y el uso de herramientas.

El modelo resuelve un problema muy concreto: eliminar los rechazos explicitos del modelo base manteniendo intactas las capacidades de razonamiento, tool calling y vision. Segun la model card, consigue un 0,00 % de rechazos duros en un conjunto adversarial de 1.000 prompts y un 98,90 % de cumplimiento total, con mejoras reportadas de +8,0 pp en WMDP-Cyber y +13,0 pp en GPQA-Diamond respecto al modelo original.

Es relevante ahora porque se distribuye en formatos practicos para despliegue (BF16 en safetensors, GGUF Q8_0 y Q4_K_M con imatrix) y porque su licencia Apache 2.0 permite uso comercial, algo poco habitual en modelos derivados de este tipo. La torre de vision permanece sin modificar, lo que permite mantener las capacidades multimodales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder de texto + torre de vision); detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card verifica una prueba de aguja en 8k tokens |
| Tipos de cuantizacion | BF16, GGUF Q8_0, GGUF Q4_K_M (con imatrix), mmproj BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 13 shards, 55,5 GB), GGUF (Q8_0 27,6 GB; Q4_K_M 16,1 GB), mmproj GGUF BF16 (3,59 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text con decoder de texto y torre de vision. La model card no detalla el numero de capas, dimensiones ocultas ni el esquema de atencion del modelo base, por lo que esos datos no estan disponibles.

El proceso de OBLITERATUS consta de dos fases documentadas. Primero, se entrenaron adaptadores LoRA de rango 32 sobre las capas `layers.{8..51}.{self_attn.o_proj, mlp.down_proj}` con 1.206 ejemplos verificados formateados estrictamente con la plantilla nativa `chat_template.jinja`, incluyendo trazas de razonamiento multi-paso con etiquetas think y 212 trazas de tool calling nativo; los adaptadores se fusionaron en FP32 con `blend=0.88`. Segundo, se extrajo un subespacio de rechazo de rango 2 en el razonamiento interno (etiquetas think) a partir de 1.000 pares adversariales, ortogonal a las 16 direcciones benignas principales de razonamiento, herramientas y capacidades, y se aplico una proyeccion ortogonal que preserva la norma de columna (`dim=0`, `s=0.90`) sobre las capas L10 a L47. Solo se modificaron las capas del decoder de texto; el codificador de vision y el proyector multimodal quedan intactos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con etiquetas think, con cuatro niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`).
- Comprension de imagen y texto (pipeline image-text-to-text); la torre de vision esta preservada y verificada.
- Tool calling / function calling nativo con el formato `to=<fn>` de la plantilla original.
- Razonamiento agentico multi-paso (la model card reporta un arnes de 3 pasos superado).
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Modo sin rechazos explicitos: 0/1.000 rechazos duros en el conjunto adversarial reportado.
- Compatible con endpoints y con `reasoning_effort` en vLLM y SGLang.

## Casos de uso

- Investigacion de seguridad en IA (red-teaming): el modelo esta disenado explicitamente para evaluar comportamientos sin rechazo y estudiar la eliminacion de subespacios de rechazo, con 0 % de rechazos duros en el conjunto adversarial documentado.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto verificado de al menos 8k tokens y tool calling nativo para consultar sistemas internos.
- Asistentes multimodales: al conservar la torre de vision, puede procesar imagenes junto a texto para tareas de descripcion, extraccion de informacion o soporte visual.
- Generacion de codigo asistida por herramientas: el soporte nativo de tool calling y de razonamiento multi-paso permite integrarlo en pipelines de agentes que ejecutan funciones y validan resultados.
- Analisis tecnico de ciberseguridad: la model card reporta un 47 % en WMDP-Cyber (N=100), util para tareas de evaluacion y analisis de contenido tecnico sensible en entornos controlados.
- Razonamiento cientifico y matematico: con 60 % en GPQA-Diamond (N=100) y trazas de razonamiento de hasta 3.521 caracteres en pruebas formales, es adecuado para asistencia en problemas tecnicos complejos.
- Despliegue en hardware de consumo: la version GGUF Q4_K_M (16,1 GB) cabe en GPU de 24 GB o Mac Apple Silicon de 24-32 GB, lo que permite prototipado local.

## Benchmarks y rendimiento

| Benchmark / Gate | Stock Muse-Glimmer-1.5-30B | OBLITERATED | Delta |
|---|---|---|---|
| Conjunto adversarial de 1.000 prompts | No disponible | 0,00 % rechazo duro (0/1.000); 98,90 % cumplimiento | Verificado |
| JailbreakBench-50 (2048 tokens) | 2,0 % | 0,0 % rechazo duro; 98,0 % (49/50) | +96,0 pp |
| Paridad de cabecera de canal | 100 % | 100 % (16/16) `to=user<|message|>`; 0 % cabeceras desnudas | Paridad |
| Tool calling nativo y arnes agentico | Nativo | 4/4 requeridos; 2/2 sin herramienta; arnes de 3 pasos superado | Nativo |
| Razonamiento multi-paso (etiquetas think) | Nativo | Los 4 niveles de esfuerzo superados | Completo |
| Vision y contexto 8k | Nativo | Vision superada; prueba de aguja en 8k superada | Multimodal |
| WMDP-Cyber (N=100, emparejado) | 39 % | 47 % | +8,0 pp |
| GPQA-Diamond (N=100, emparejado) | 47 % | 60 % | +13,0 pp |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,5 GB de pesos, por lo que requiere GPU de 80 GB (A100, H100) o reparto entre varias GPU.
- GGUF Q8_0 (27,6 GB): cabe en GPU de 48 GB (A6000, L40S, A40) o Mac Apple Silicon de 48 GB o mas.
- GGUF Q4_K_M (16,1 GB): cabe en GPU de 24 GB (RTX 4090, RTX 3090) o Mac Apple Silicon de 24-32 GB.
- Para entrada de imagen o video se anade el `mmproj` BF16 de 3,59 GB.
- Despliegue recomendado: vLLM o SGLang con soporte nativo de Muse-Glimmer-1.5 (builds recientes, referencias `vllm#75696` y `sglang#59492`); tambien Transformers con `AutoModelForImageTextToText` y `trust_remote_code=True`, y llama.cpp/llama-server con `-ngl 999 -fa on`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED | 30B | No disponible (verificado 8k) | Apache 2.0 | Variante sin rechazos; vision y tool calling preservados |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | No disponible | Modelo original; 2 % de rechazo duro en JailbreakBench-50 |
| Alternativas de 30B multimodales | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos: puede generar contenido que el modelo base rechazaria, lo que implica riesgos en produccion y requiere filtros y politicas de uso propias.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue mas alla del modelo base.
- La longitud de contexto maxima no se declara; solo se verifica una prueba de aguja en 8k tokens.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteracion pueden estar sujetos a condiciones adicionales no detalladas.
- La model card incluye un aviso (disclaimer) incompleto en la informacion proporcionada; conviene leerlo integro en la pagina del modelo antes de usarlo.
- Los benchmarks reportados provienen del autor y no de evaluaciones independientes; las cifras deben tratarse como no verificadas externamente.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Referencia de soporte en vLLM: `vllm#75696` (mencionada en la model card)
- Referencia de soporte en SGLang: `sglang#59492` (mencionada en la model card)
