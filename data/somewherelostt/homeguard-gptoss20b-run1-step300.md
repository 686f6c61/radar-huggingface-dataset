# somewherelostt/homeguard-gptoss20b-run1-step300

## Resumen

`somewherelostt/homeguard-gptoss20b-run1-step300` es un ajuste fino (fine-tune) del modelo abierto `openai/gpt-oss-20b` de OpenAI, publicado por el usuario `somewherelostt`. Se trata de un checkpoint intermedio de un entrenamiento (paso 300 de la "run1"), orientado aparentemente a tareas de tipo conversacional y etiquetado con el término "halo", probablemente relacionado con la herramienta de ajuste fino Unsloth empleada en el proceso. El modelo conserva la arquitectura y el tamaño del original: 20.914.757.184 parámetros totales según los pesos en safetensors.

El modelo base `gpt-oss-20b` es un transformer con mezcla de expertos (MoE) de aproximadamente 21.000 millones de parámetros totales y 3.600 millones activos, diseñado para razonamiento, tareas agénticas y uso local con baja latencia. Emplea cuantización nativa MXFP4 en las capas MoE, lo que permite ejecutarlo en torno a 16 GB de memoria. Está entrenado sobre el formato de respuesta "harmony" de OpenAI y solo funciona correctamente con dicho formato.

La relevancia de este checkpoint concreto es limitada: se trata de un artefacto de experimentación con 33 descargas y sin documentación propia más allá de la model card heredada del modelo base. No incluye información sobre el dataset de ajuste, hiperparámetros ni evaluación. Resulta útil como ejemplo de fine-tune sobre gpt-oss-20b, pero no debe considerarse un modelo listo para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia gpt_oss |
| Parametros totales | 20.914.757.184 (aprox. 20,9 B) |
| Parametros activos | 3,6 B (heredado del modelo base gpt-oss-20b) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 nativa en capas MoE (modelo base); otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `gpt-oss-20b` de OpenAI: un transformer con mezcla de expertos de aproximadamente 21.000 millones de parámetros totales y 3.600 millones activos por token. Las capas MoE emplean cuantización nativa MXFP4, una decisión de diseño que reduce la huella de memoria hasta permitir la inferencia en torno a 16 GB. El modelo base fue entrenado sobre el formato de respuesta "harmony", que estructura los turnos de conversación y las canalizaciones de razonamiento; usarlo fuera de ese formato produce comportamiento incorrecto.

Sobre el proceso de ajuste fino de este checkpoint concreto no se dispone de información: la model card no detalla el dataset, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas del repositorio indican el uso de Unsloth y compatibilidad con vLLM, y el nombre sugiere un entrenamiento supervisado de tipo conversacional detenido en el paso 300. No hay información sobre innovaciones técnicas adicionales introducidas por el autor.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento con niveles de esfuerzo configurables (low, medium, high) según el modelo base.
- Cadena de pensamiento completa accesible mediante etiquetas think, útil para depuración y no pensada para mostrarse al usuario final.
- Soporte de function calling y tool calling nativo del modelo base.
- Capacidades agénticas: navegación web y ejecución de código Python según la documentación del modelo base.
- Salidas estructuradas (structured outputs) compatibles con el formato harmony.
- Capacidades multilingües: no documentadas para este checkpoint.
- Ajuste fino adicional orientado a conversación, según el nombre y las etiquetas del repositorio.

## Casos de uso

- Experimentación con fine-tuning: sirve como referencia de checkpoint intermedio para comparar el efecto del ajuste frente al `gpt-oss-20b` original en tareas conversacionales.
- Prototipado de asistentes conversacionales: al conservar el formato harmony y el soporte de tool calling, puede integrarse en prototipos de chatbot con llamadas a funciones, siempre que se valide su comportamiento.
- Evaluación de pipelines de entrenamiento: útil para estudiar cómo evoluciona un modelo MoE durante el ajuste supervisado en pasos tempranos (paso 300).
- Despliegue local de bajo coste: gracias a la cuantización MXFP4 del modelo base, cabe en GPUs de consumo con alrededor de 16 GB, lo que permite probarlo en estaciones de trabajo sin infraestructura dedicada.
- Servicio compatible con OpenAI: puede levantarse con vLLM como servidor compatible con la API de OpenAI para pruebas de integración en aplicaciones existentes.
- Investigación sobre razonamiento: permite inspeccionar la cadena de pensamiento con etiquetas think para analizar el comportamiento del modelo en tareas de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 16 GB para el modelo base en MXFP4; el checkpoint en safetensors ocupa 41,9 GB en el repositorio, por lo que la carga en precisión completa requiere más memoria.
- GPU recomendadas: H100 para el modelo base de 120B; para este 20B, GPUs con 16-24 GB como RTX 4090, RTX 3090 o A10G son suficientes en cuantización MXFP4.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y modelos con al menos 16 GB, según las indicaciones del modelo base.
- Opciones de despliegue: vLLM (con la build específica para gpt-oss), Transformers, Ollama, LM Studio y llama.cpp para cuantizaciones GGUF.
- Latencia y throughput: no disponibles para este checkpoint concreto; el modelo base está optimizado para baja latencia gracias a sus 3,6 B de parámetros activos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| homeguard-gptoss20b-run1-step300 | 20,9 B | 3,6 B | no disponible | Apache 2.0 | Hugging Face (33 descargas) |
| openai/gpt-oss-20b | 21 B | 3,6 B | no disponible | Apache 2.0 | Hugging Face (modelo base oficial) |
| openai/gpt-oss-120b | 117 B | 5,1 B | no disponible | Apache 2.0 | Hugging Face (modelo oficial) |

El checkpoint aquí descrito no aporta mejoras documentadas frente a su modelo base; la comparación relevante es con el `gpt-oss-20b` original, que cuenta con model card completa, soporte oficial y ecosistema de herramientas. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 300) de un entrenamiento sin documentar: no hay garantía de convergencia ni de calidad final.
- Ausencia total de información sobre el dataset de ajuste: riesgo de sesgos desconocidos introducidos durante el fine-tune.
- Riesgo de alucinación inherente al modelo base, no evaluado en este checkpoint.
- Requiere el formato harmony para funcionar correctamente; su uso fuera de él produce resultados incorrectos.
- La cadena de pensamiento con etiquetas think no debe mostrarse a usuarios finales.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin evaluaciones publicadas: no apto para producción sin validación propia.
- El repositorio tiene un tamaño de 41,9 GB, superior a la huella de inferencia del modelo base cuantizado, lo que puede complicar el despliegue directo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/somewherelostt/homeguard-gptoss20b-run1-step300
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Colección gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guías de uso: https://cookbook.openai.com/topic/gpt-oss
- System card: https://openai.com/index/gpt-oss-model-card
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
