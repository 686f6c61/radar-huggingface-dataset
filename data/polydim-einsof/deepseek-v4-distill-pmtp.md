# Polydim-Einsof/deepseek-v4-distill-pmtp

## Resumen

deepseek-v4-distill-pmtp es un artefacto publicado en Hugging Face por el usuario Polydim-Einsof que se presenta explicitamente como un "Continuous Stiefel Procrustes Projector" (PMTP), es decir, un conjunto de matrices de proyeccion isometrica de alta dimension y no un adaptador PEFT convencional. El propio autor indica en la model card que el artefacto no es cargable con PEFT (`peft_loadable: false`) y que su funcion es actuar como un "bus de telepatia" de memoria compartida entre representaciones latentes y nodos de computo, mediante un protocolo denominado PMTP (Phantom Memory Transfer Protocol). El modelo base declarado es deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.000 millones de parametros derivado de Qwen2.5 y destilado de DeepSeek-R1.

El repositorio tiene un tamano de 0,3 GB, lo que es coherente con un conjunto de matrices de proyeccion y no con pesos completos de un modelo de 7B. No incluye pesos del modelo base ni un tokenizador propio; el pipeline declarado es text-generation y la licencia es "other", sin texto de licencia disponible. La model card afirma una invariancia de variedad `||W^T W - I_k||_F <= 1e-15` obtenida mediante retraccion polar de orden 4, y menciona un paquete Python integrado llamado `qlora_2027_core/`.

La relevancia de esta ficha es fundamentalmente cautelar: el artefacto emplea terminologia no estandar (telepatia de zero-token, memoria fantasma, ALADIN:9999) y no aporta evidencias verificables de rendimiento, datos de entrenamiento ni evaluaciones. Cualquier uso en produccion deberia tratarse como experimental y no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matrices de proyeccion isometrica (Stiefel/Procrustes) sobre el modelo base DeepSeek-R1-Distill-Qwen-7B; no es un modelo completo |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB y contiene matrices de proyeccion, no pesos completos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base si se aplica, no declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sin texto de licencia disponible) |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, tensor `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto no describe un modelo de lenguaje entrenado, sino un conjunto de matrices de proyeccion (`pmtp_projection` y `stiefel_matrix`) que, segun el autor, satisfacen una restriccion de ortogonalidad sobre la variedad de Stiefel con tolerancia Frobenius de 1e-15, obtenida mediante una retraccion polar de orden 4. La model card no detalla el proceso de obtencion de dichas matrices, ni el dataset, ni el numero de tokens, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se especifica la dimension de las matrices ni el rango k de la proyeccion.

El modelo base declarado, DeepSeek-R1-Distill-Qwen-7B, es un transformer denso de 7B parametros derivado de Qwen2.5-7B y destilado a partir de trayectorias de razonamiento de DeepSeek-R1. Sin embargo, este repositorio no contiene esos pesos: solo el proyector y, segun la model card, un paquete Python `qlora_2027_core/`. No hay informacion sobre innovaciones tecnicas verificables como decodificacion especulativa, atencion lineal o modos de pensamiento implementados en el artefacto.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision propias del artefacto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- El autor atribuye al artefacto una funcion de alineamiento geodesico entre representaciones latentes y nodos de computo mediante un "PMTP Telepathy Bus" con memoria compartida zero-copy, sin especificar la interfaz real ni ejemplos de uso funcionales.
- No se incluye tokenizador, configuracion de generacion ni plantilla de chat.

## Casos de uso

- Investigacion sobre tecnicas de proyeccion isometrica: el artefacto podria servir como material de estudio para experimentar con matrices de Stiefel y retracciones polares, siempre que se valide de forma independiente la propiedad de ortogonalidad declarada.
- Experimentacion academica con adaptaciones no PEFT: util como referencia para comparar enfoques de adaptacion basados en proyecciones frente a LoRA convencional, asumiendo que el autor publique el codigo de carga completo.
- Auditoria de artefactos sospechosos: el repositorio es un caso practico para probar pipelines de revision de modelos en Hugging Face que detecten terminologia no estandar y ausencia de evaluaciones.
- Reproduccion de la invariancia declarada: un investigador puede cargar `stiefel_matrix.safetensors` con safetensors y comprobar numericamente si `||W^T W - I_k||_F` cumple la tolerancia indicada.
- Docencia sobre licencias y trazabilidad: sirve para ilustrar los riesgos de publicar artefactos con licencia "other" sin texto y sin model card verificable.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, RAG, agentes ni ninguna aplicacion de usuario final, porque no hay evidencia de que el artefacto produzca texto coherente por si mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no aporta comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto; si se combinara con el modelo base DeepSeek-R1-Distill-Qwen-7B en precision bf16, se requeririan aproximadamente 15-16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB, aunque estos calculos corresponden al modelo base y no al proyector.
- GPU recomendadas: no disponibles para el artefacto; para el modelo base, una RTX 4090 (24 GB) o A100/H100 serian adecuadas en bf16.
- Cabe en GPU de consumo: el proyector (0,3 GB) cabe en cualquier GPU, pero no es util por si solo; el modelo base requiere al menos 8-12 GB en cuantizacion agresiva.
- Opciones de despliegue: no disponibles para el artefacto; el modelo base es compatible con vLLM, llama.cpp, Ollama y TGI, pero el repositorio no incluye instrucciones de integracion con estos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (proyectores Stiefel/Procrustes publicados como artefactos independientes) y la informacion proporcionada no permite establecer comparaciones fiables con adaptadores LoRA, modelos destilados de 7B u otras alternativas.

## Limitaciones y advertencias

- El artefacto no es un modelo de lenguaje funcional por si mismo: requiere el modelo base y, presumiblemente, codigo adicional no documentado para integrarse.
- La model card emplea terminologia no estandar y afirmaciones no verificables ("telepatia de zero-token", "memoria fantasma", "ALADIN:9999") sin papers, repositorios ni evaluaciones que las respalden.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion, porque no se han publicado evaluaciones.
- La licencia es "other" sin texto disponible, lo que impide determinar si el uso comercial esta permitido.
- No se declaran idiomas soportados ni longitud de contexto, y el repositorio no incluye tokenizador ni configuracion de generacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- Cualquier uso en produccion deberia considerarse experimental y someterse a una auditoria de codigo y de pesos antes de integrarse en un pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/deepseek-v4-distill-pmtp
- Modelo base declarado: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
