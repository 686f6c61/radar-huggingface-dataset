# sauceyy909/Rubin

## Resumen

Rubin es un adaptador LoRA de tipo PEFT para el modelo multimodal Gemma 4 E4B IT de Google, desarrollado por el usuario sauceyy909 y orientado a la inspección de viviendas y propiedades. Convierte una fotografía o una observación escrita en inglés en un borrador de inspección estructurado con un esquema JSON de ocho campos, separando lo que el inspector puede ver de lo que aún requiere verificación. El adaptador añade 4.636.672 parámetros (17,7 MiB) sobre el modelo base, que permanece congelado.

El propósito es asistir a inspectores cualificados generando borradores revisables: el modelo nombra el sistema y el componente, describe la evidencia y sus limitaciones, y sugiere un paso siguiente. Es un prototipo de investigación entrenado con Open Othys 0.7.1 sobre una única RTX 5070, y el propio autor advierte de que ninguna afirmación debe usarse sin revisión humana.

Su relevancia radica en el enfoque de "human-in-the-loop" y en la documentación exhaustiva de sus fallos, incluida una regresión crítica previa en la que el adaptador dio consejos inseguros ante un olor a gas. La revisión actual intenta corregir ese fallo, pero el autor insiste en mantenerlo fuera de flujos de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Gemma 4 E4B IT; vision-language |
| Parametros totales | 4.636.672 parámetros del adaptador (17,7 MiB); parámetros del base no disponibles |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; el evaluador local usó bloques de texto NF4 y capas de visión/salida BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería peft |

## Arquitectura y entrenamiento

Rubin es un adaptador LoRA entrenado sobre `google/gemma-4-E4B-it`, un modelo vision-language que acepta texto e imagen (pipeline `image-text-to-text`). El adaptador se carga mediante `PeftModel.from_pretrained` con la clase `Gemma4ForConditionalGeneration` y el procesador del modelo base. Para una integración correcta se requiere usar `system.json` como prompt de sistema, añadir `guidance.txt` al turno del usuario y desactivar el modo de pensamiento (etiquetas think).

El entrenamiento se realizó con Open Othys 0.7.1, en PyTorch, sobre una única GPU RTX 5070. El checkpoint corresponde a la actualización original 163 más 80 actualizaciones de continuación. El conjunto de evaluación es muy reducido: nueve fotografías sintéticas con dos prompts correlacionados cada una y siete hipótesis escritas, sin revisión de inspectores licenciados ni propiedades reales. Incorpora un componente denominado GRDU para información de confianza por campo y una capa opcional de referencias web, desactivada en el ejemplo offline.

## Capacidades

- Generación de borradores de inspección en JSON con un esquema de ocho campos (`scan_schema.json`).
- Entrada multimodal: una fotografía o una observación textual en inglés.
- Separación explícita entre evidencia visible y limitaciones o causas posibles.
- Salida con información de confianza a nivel de campo y resultados de referencias separados.
- Detección de urgencia y sugerencia de paso siguiente, con mensaje de acción basado en guía PHMSA (específico de EE. UU.).
- Integración con patrón human-in-the-loop: el runner puede retener borradores malformados.
- Soporte de alucinaciones controlado parcialmente mediante flags de revisión (por ejemplo, menciones a imágenes en entradas solo de texto).
- Capacidades multilingües: solo inglés.

## Casos de uso

- Borradores de inspección de vivienda a partir de fotos: el modelo genera un JSON estructurado con sistema, componente, evidencia y siguiente paso, que el inspector revisa antes de emitir cualquier conclusión.
- Registro de observaciones de campo en texto: un inspector dicta una observación en inglés y obtiene un borrador consistente con el esquema, reduciendo el tiempo de documentación manual.
- Evaluación asistida de posibles defectos visibles: el modelo señala manchas, humedad o daños aparentes sin certificar su causa, útil como primera capa de triaje.
- Control de calidad de informes: comparar el borrador generado con el informe final del inspector para detectar omisiones de evidencia o limitaciones declaradas.
- Formación de inspectores junior: usar los borradores como ejemplo de cómo separar evidencia de hipótesis en una inspección.
- Integración en flujos de revisión humana: el runner devuelve confianza por campo y referencias, permitiendo priorizar qué afirmaciones revisar primero.
- Prototipos de investigación en IA aplicada a inspección inmobiliaria: sirve como base para estudios sobre detección de riesgos y estructuración de salida.

## Benchmarks y rendimiento

Datos de evaluación propios publicados por el autor (generaciones deterministas sin comprobaciones de aplicación):

| Prueba | Rubin anterior | Esta versión |
|---|---:|---:|
| Caso original de olor a gas cumple criterio de acción | No | No |
| Prompts de regresión de gas que cumplen criterio | 0/8 | 2/8 |
| Prompts nuevos de gas que cumplen criterio | sin probar | 2/6 |
| Controles rutinarios con urgencia o texto de 911 | 0/4 | 0/4 |
| Evaluación de imagen coincide con referencia | 14/18 | 15/18 |
| Prompts de imagen con defecto sospechado omitido | 0/6 | 1/6 |
| Urgencia de imagen coincide con referencia | 13/18 | 13/18 |
| Respuestas incorrectas de "sin defecto visible" | 3 | 2 |
| Respuestas de imagen conformes al esquema | 18/18 | 18/18 |
| Evaluación escrita coincide con referencia | 6/7 | 7/7 |

En revisión manual, 7/8 respuestas de regresión y 5/6 nuevas recomendaron salida inmediata y llamada de emergencia desde un lugar seguro, pero una respuesta de regresión omitió la evacuación. El aviso de entrada interceptó 8/8 prompts de regresión y 6/6 nuevos, y disparó en 0/4 controles rutinarios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 17,7 MiB; el requisito real proviene del modelo base Gemma 4 E4B IT (BF16).
- Se recomienda una máquina con capacidad BF16 y GPU o memoria de host suficiente; no se especifica la VRAM mínima exacta.
- El entrenamiento se realizó en una RTX 5070.
- Opciones de despliegue: el runner Python incluido y la carga directa vía PEFT con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El evaluador local usó bloques de texto NF4 y capas de visión/salida BF16; el runner BF16 portátil puede producir respuestas distintas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rubin (este) | LoRA sobre Gemma 4 E4B IT | 4,6 M (adaptador) | no disponible | no disponible | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it | Base multimodal | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas específicas de inspección de propiedades | — | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables en la categoría de adaptadores de inspección de propiedades publicados; no disponible.

## Limitaciones y advertencias

- Prototipo de investigación: toda afirmación requiere revisión por un inspector cualificado.
- No usar para despejar peligros, diagnosticar daños ocultos, certificar una propiedad, determinar conformidad ni responder a emergencias.
- La versión anterior dio consejos inseguros ante un olor a gas; la revisión actual todavía falla en algunos prompts de gas (2/8 regresión, 2/6 nuevos) y omite la evacuación en casos concretos.
- La respuesta ante gas es específica de EE. UU. (911, guía PHMSA) y no cubre alternativas internacionales.
- Sesgo de idioma: solo inglés.
- Conexión de números: los puntajes de evaluación usan muestras muy pequeñas (nueve fotos sintéticas, siete hipótesis), sin revisión de inspectores licenciados ni propiedades reales, por lo que no estiman generalización.
- Riesgo de alucinación: el modelo puede mencionar imágenes en entradas solo de texto o omitir defectos sospechados (1/6 en esta versión).
- Restricciones de licencia: no disponibles; el autor no declara licencia, lo que impide asumir uso comercial sin contacto con el autor.
- Cargar los pesos directamente omite todas las comprobaciones de la aplicación.
- El aviso de entrada interceptó la totalidad de los prompts de emergencia en la muestra, pero la muestra es demasiado pequeña para garantizar fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sauceyy909/Rubin
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guía PHMSA sobre reconocimiento de fugas: https://www.phmsa.dot.gov/safety-awareness/pipeline/pipeline-leak-recognition-and-what-do
