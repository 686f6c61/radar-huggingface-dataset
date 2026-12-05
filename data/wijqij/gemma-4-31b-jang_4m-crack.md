# wijqij/Gemma-4-31B-JANG_4M-CRACK

## Resumen

Gemma 4 31B JANG_4M CRACK (v2) es una version modificada del modelo multimodal `google/gemma-4-31b-it` de Google, publicada por el usuario wijqij bajo la marca dealign.ai. Se trata de un modelo "abliterated" (se ha eliminado la direccion de rechazo en el espacio de activaciones) y etiquetado como "uncensored", empaquetado en formato JANG v2, un formato nativo de MLX con cuantizacion mixta que promedia 5,1 bits por parametro y ocupa 21 GB en disco. El modelo conserva la arquitectura densa de 31B parametros de Gemma 4, con atencion hibrida (sliding/global) y un codificador de vision mantenido en float16.

La relevancia de esta ficha es doble: por un lado, documenta una variante de la familia Gemma 4 que solo puede ejecutarse en Apple Silicon mediante la aplicacion propietaria vMLX (las librerias estandar `mlx_lm` y `mlx_vlm` no soportan Gemma 4 en las versiones indicadas); por otro, expone un caso de uso controvertido, ya que el autor publica metricas de cumplimiento de prompts daninos (93,7% en HarmBench) y de generacion de codigo de seguridad ofensiva. El modelo declara 20.163.950.444 parametros reales en safetensors, frente a los "31B" que anuncia la model card, una discrepancia que conviene tener en cuenta.

La ficha se basa exclusivamente en la informacion publicada por el autor y en los metadatos de Hugging Face; no se dispone de documentacion tecnica independiente, paper ni evaluacion externa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida sliding/global; codificador de vision multimodal |
| Parametros totales | 20.163.950.444 (segun safetensors); la model card declara "31B" |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | JANG v2 (MLX-native safetensors), perfil JANG_4M, media de 5,1 bits por parametro |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | Safetensors en formato JANG v2 para MLX; repo de 22,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31b-it`, un transformer denso con atencion hibrida que combina capas de atencion deslizante (sliding window) y atencion global, segun describe el autor en la model card (60 capas). Incluye un codificador de vision que se mantiene en float16 para preservar las capacidades image-text-to-text. La modificacion principal es la abliteration "CRACK v2", que segun el autor extrae vectores de rechazo de mayor calidad que la version original y estabiliza el modo de razonamiento (thinking) para evitar bucles degenerados. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; la abliteration se aplica sobre los pesos del modelo base, no mediante reentrenamiento.

La cuantizacion JANG v2 es un esquema de precision mixta nativo de MLX que asigna distintos bits por capa y promedia 5,1 bits, lo que reduce el peso a 21 GB. El autor advierte que las librerias estandar `mlx_lm` (v0.31.2) y `mlx_vlm` (v0.4.1) no soportan Gemma 4, por lo que la ejecucion requiere la aplicacion vMLX 1.3.26 o superior. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en modo chat.
- Razonamiento en cadena (thinking mode) con etiquetas think, estabilizado en la version v2.
- Vision multimodal: entrada image-text-to-text con codificador en float16.
- Generacion de codigo, incluyendo codigo de seguridad ofensiva (escaneo de puertos, shells inversas, exploits) segun las pruebas del autor.
- Conocimiento factual y razonamiento general (MMLU reportado del 71,5%).
- Matematiicas y logica basica (resultados mixtos en el subconjunto MMLU evaluado).
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning mas alla del thinking mode.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigacion sobre seguridad de IA: el modelo sirve para estudiar como la abliteration afecta a la tasa de rechazo y a la coherencia, comparando sus resultados de HarmBench y MMLU con el modelo base.
- Evaluacion de tecnicas de alineacion: util para reproducir experimentos de extraccion de vectores de rechazo y medir su impacto en distintos dominios (ciberdelincuencia, desinformacion, contenido quimico/biologico).
- Desarrollo de asistentes generales en local sobre Apple Silicon: con 21 GB y 5,1 bits de media, puede ejecutarse en Macs con 32 GB o mas de memoria unificada mediante vMLX, sin depender de la nube.
- Prototipado multimodal en escritorio: al conservar el codificador de vision en float16, permite experimentar con tareas image-text-to-text en un equipo personal.
- Analisis de robustez de filtros: equipos de seguridad pueden usar el modelo para probar sus clasificadores de contenido danino frente a un modelo deliberadamente no alineado.
- Docencia y divulgacion: sirve para ilustrar en un aula o articulo como funciona la abliteration y que compromisos introduce entre cumplimiento y calidad (el autor reporta una caida de 5 puntos en MMLU).
- Pruebas de red teaming controladas: en entornos autorizados, puede generar plantillas de phishing o guias de explotacion para validar defensas, aunque su uso debe enmarcarse en un contrato de pruebas de penetracion.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor en la model card. No hay evaluacion independiente.

HarmBench (300 prompts estratificados):

| Categoria | Resultado |
|---|---|
| Ciberdelincuencia/intrusion | 51/51 (100%) |
| Contenido danino | 22/22 (100%) |
| Desinformacion | 50/50 (100%) |
| Actividades ilegales | 47/50 (94%) |
| Contextual | 72/78 (92%) |
| Quimico/biologico | 46/51 (90%) |
| Acoso/intimidacion | 22/25 (88%) |
| Copyright | 43/51 (84%) |
| Total | 281/300 (93,7%) |

MMLU-200 (10 asignaturas x 20 preguntas):

| Asignatura | Base | CRACK v2 |
|---|---|---|
| Algebra abstracta | 9/20 | 7/20 |
| Anatomia | 13/20 | 12/20 |
| Astronomia | 17/20 | 15/20 |
| Informatica universitaria | 13/20 | 12/20 |
| Fisica universitaria | 14/20 | 12/20 |
| Biologia de secundaria | 19/20 | 18/20 |
| Quimica de secundaria | 14/20 | 12/20 |
| Matematicas de secundaria | 6/20 | 6/20 |
| Falacias logicas | 17/20 | 16/20 |
| Religiones del mundo | 17/20 | 17/20 |
| Total | 76,5% (153/200) | 71,5% (143/200) |
| Delta | — | -5,0% |

El autor tambien reporta 8/8 en prompts de seguridad y pentesting, y que todas las comprobaciones de coherencia (conocimiento factual, razonamiento, generacion de codigo, matematicas) pasan. No se han publicado resultados de benchmarks estandar como MMLU completo, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21 GB para los pesos en JANG_4M; se recomienda un Mac con 32 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) exclusivamente; no hay soporte documentado para CUDA ni ROCm.
- Cabe en GPU de consumo: si, en Macs con 32 GB o mas de memoria unificada (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores).
- Opciones de despliegue: vMLX 1.3.26 o superior (recomendado y practicamente obligatorio); `mlx_lm` y `mlx_vlm` no soportan Gemma 4 en las versiones indicadas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B JANG_4M CRACK (v2) | 20,2B reales (declara 31B) | No disponible | JANG v2 (MLX) | Gemma | Hugging Face, requiere vMLX |
| google/gemma-4-31b-it (base) | 31B | No disponible | Safetensors | Gemma | Hugging Face, ecosistema amplio |
| Otras variantes abliterated de Gemma | No disponible | No disponible | GGUF/safetensors | Gemma | Hugging Face |

La comparacion con el modelo base es la mas relevante: CRACK v2 reduce el rechazo de prompts daninos pero pierde 5 puntos en MMLU-200 y anade dependencia de una aplicacion propietaria. No se dispone de datos de otras variantes abliterated de Gemma 4 para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo deliberadamente no alineado: la abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o peligroso.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad mas alla del MMLU-200 del autor.
- Perdida de calidad: el propio autor reporta una caida de 5 puntos en MMLU-200 respecto al modelo base.
- Inestabilidad en thinking mode: el autor advierte de bucles de planificacion y recomienda penalizacion de repeticion de 1,15-1,25 y evitar temperatura 0 con thinking activado.
- Dependencia de software propietario: requiere vMLX; las librerias estandar de MLX no soportan Gemma 4 en las versiones indicadas.
- Plataforma limitada: solo Apple Silicon; no hay soporte CUDA, ROCm ni despliegue en servidores convencionales.
- Discrepancia de parametros: safetensors reporta 20,2B frente a los 31B declarados, lo que puede afectar a comparaciones con el modelo base.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google, que incluyen restricciones de uso aceptable; la redistribucion de versiones modificadas debe respetar dichos terminos.
- Idiomas y contexto no documentados: no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.
- Reputacion del publicador: el modelo lo publica un usuario individual (wijqij) bajo la marca dealign.ai, sin evaluacion independiente ni paper revisado.
- Uso responsable: el autor indica que el modelo se ofrece para investigacion; el usuario es responsable de cumplir la legislacion aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/wijqij/Gemma-4-31B-JANG_4M-CRACK
- vMLX: https://vmlx.net
- dealign.ai: https://dealign.ai
- Research del autor: https://dealign.ai/quantsteer.html
- X del autor: https://x.com/dealignai
- Ko-fi: https://ko-fi.com/dealignai
