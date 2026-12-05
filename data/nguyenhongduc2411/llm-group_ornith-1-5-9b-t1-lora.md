# nguyenhongduc2411/LLM-Group_Ornith-1.5-9B-T1-LoRA

## Resumen

LLM-Group_Ornith-1.5-9B-T1-LoRA es un adaptador LoRA publicado por el usuario nguyenhongduc2411 sobre el modelo base ornith-ai/Ornith-1.5-9B. No se trata de un modelo completo, sino de un ajuste fino ligero (low-rank adaptation) empaquetado en formato GGUF para su uso con llama.cpp. Su proposito es muy concreto: la evaluacion automatica de ejercicios de programacion en C++ mediante una rubrica de calificacion, dentro del contexto de un proyecto academico denominado LLM Challenge.

El adaptador se entreno con un conjunto muy reducido de 303 ejemplos: aproximadamente 207 ejercicios sinteticos generados por un LLM y 32 ejercicios reales anonimizados de estudiantes, etiquetados por el profesor del proyecto y repetidos tres veces cada uno. La configuracion de entrenamiento fue r=16, alpha=32, 3 epocas y semilla 42. El repositorio solo contiene los pesos del adaptador (unos 29 millones de parametros, 0,1 GB), no los datos de entrenamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion educativa, no de un modelo de proposito general. Su interes radica en mostrar un caso practico de ajuste fino de bajo coste para una tarea de evaluacion estructurada, y en ilustrar el uso de adaptadores LoRA en formato GGUF sobre un modelo base de 9B. No dispone de benchmarks publicos ni de documentacion tecnica mas alla de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (low-rank adaptation) sobre transformer ornith-ai/Ornith-1.5-9B |
| Parametros totales | 29.097.984 (solo adaptador); modelo base de 9B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada) |
| Tipos de cuantizacion | GGUF (archivo t1_ornith_synth.gguf); base cargada en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo base ornith-ai/Ornith-1.5-9B, que se carga en su variante cuantizada Q4_K_M en formato GGUF. La inferencia se realiza con llama.cpp, que aplica el adaptador sobre el modelo base en tiempo de ejecucion. No se documenta la arquitectura interna del modelo base (tipo de atencion, numero de capas, vocabulario) mas alla de su tamano nominal de 9B.

El entrenamiento uso 303 ejemplos: unos 207 ejercicios sinteticos generados por un LLM y 32 ejercicios reales de estudiantes anonimizados, etiquetados por el profesor y repetidos tres veces cada uno. Se entrenaron 3 epocas con semilla 42. No se especifica si hubo RLHF, DPO ni otras tecnicas de alineacion adicionales. El objetivo es la calificacion de codigo C++ de nivel introductorio segun una rubrica, una tarea de evaluacion estructurada mas que de generacion libre.

## Capacidades

- Calificacion de ejercicios de programacion en C++ de nivel introductorio segun una rubrica predefinida.
- Evaluacion estructurada de codigo (asignacion de puntuacion por criterios), no generacion de codigo general.
- Uso como adaptador LoRA sobre el modelo base mediante llama.cpp.
- Capacidades multilingues: no documentadas; la model card esta redactada en vietnamita e ingles, pero no se especifican idiomas de inferencia.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Calificacion asistida de practicas de C++ en un curso introductorio: el adaptador puntua entregas segun la rubrica del proyecto, sirviendo como primera pasada que el profesor revisa despues.
- Reproduccion de experimentos academicos: el script reproduce.sh permite regenerar las puntuaciones del conjunto publico, util para validar resultados de investigacion educativa.
- Prototipado de sistemas de evaluacion automatica: sirve como referencia de como ajustar un LoRA de bajo coste para una tarea de scoring estructurado.
- Formacion de evaluadores o docentes: permite comparar las puntuaciones del modelo con las de un profesor humano sobre el mismo conjunto de ejercicios.
- Investigacion sobre sesgo en evaluacion automatica: al disponer de etiquetas humanas y sinteticas, permite estudiar discrepancias entre ambas fuentes.
- Demostracion tecnica de despliegue de adaptadores LoRA en GGUF con llama.cpp en entornos con recursos limitados (adaptador de 0,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el requisito real lo marca el modelo base de 9B.
- VRAM estimada para el modelo base en Q4_K_M: aproximadamente 5,5-6,5 GB, mas overhead de contexto y del adaptador.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo con al menos 8 GB de VRAM en cuantizacion Q4_K_M.
- Despliegue: llama.cpp (soporte nativo del adaptador GGUF); no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM-Group_Ornith-1.5-9B-T1-LoRA | 29 M (adaptador) + 9B base | no disponible | Calificacion de codigo C++ | other | Hugging Face |
| Modelo base ornith-ai/Ornith-1.5-9B | 9B | no disponible | Proposito general | no disponible | Hugging Face |
| Adaptadores LoRA genericos para evaluacion de codigo | variable | variable | Evaluacion de codigo | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso restringido por el propio autor: solo para calificar ejercicios de C++ introductorio en el marco del proyecto; no debe usarse para calificacion real sin supervision humana.
- Entrenado con solo 303 ejemplos, de los cuales 207 son sinteticos; riesgo alto de sobreajuste y de generalizacion limitada a otros estilos de ejercicio o de rubrica.
- Sesgos conocidos: no documentados, pero la mezcla de datos sinteticos y de un unico profesor puede introducir sesgos de criterio de calificacion.
- Riesgo de alucinacion en las puntuaciones o justificaciones, no evaluado.
- Licencia "other": deben consultarse los terminos exactos antes de cualquier uso comercial; el modelo base puede imponer restricciones adicionales.
- No se documentan idiomas soportados ni longitud de contexto; ambos dependen del modelo base.
- El repositorio no incluye los datos de entrenamiento, lo que dificulta la auditoria del ajuste.
- Fecha de creacion y actualizacion en 2026; ecosistema y soporte no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/nguyenhongduc2411/LLM-Group_Ornith-1.5-9B-T1-LoRA
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- PEFT: https://github.com/huggingface/peft
