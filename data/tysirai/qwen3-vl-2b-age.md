# tysirai/Qwen3-VL-2B-Age

## Resumen

tysirai/Qwen3-VL-2B-Age es un modelo alojado (hosted) publicado por TysirAI que envuelve los pesos de Qwen/Qwen3-VL-2B-Instruct para una tarea concreta: la estimación de edad a partir de un recorte facial alineado. No se trata de un modelo entrenado desde cero, sino de un grafo de inferencia que carga los pesos originales de Qwen3-VL-2B-Instruct desde su repositorio (commit 89644892e4d8) y los aplica en modo zero-shot con un prompt fijo (age_integer_v1) y decodificación voraz limitada a 8 tokens nuevos.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que confirma que no redistribuye pesos. Su interés técnico radica en mostrar un patrón de empaquetado de modelos (wrappers con interfaz tipada entrada/salida) sobre un VLM de 2B parámetros, y en documentar las limitaciones de usar un modelo generativo de propósito general para una tarea de regresión numérica como la edad.

La arquitectura subyacente es la de Qwen3-VL-2B-Instruct, un transformer multimodal de la familia Qwen3-VL descrita en el informe técnico arXiv:2511.21631. La licencia es Apache-2.0 tanto para código como para pesos, mientras que los datos de entrenamiento del wrapper están sin revelar (undisclosed).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) heredada de Qwen3-VL-2B-Instruct; el wrapper define un grafo de inferencia con prompt fijo |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; la model card indica pesos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (pesos externos cargados desde Qwen/Qwen3-VL-2B-Instruct, no copiados) |

## Arquitectura y entrenamiento

El wrapper no entrena: reutiliza Qwen3-VL-2B-Instruct en modo zero-shot. La entrada es un recorte facial alineado (tipo `face`) y las salidas son `age:years` (tensor de edades reales) y `text:clean` (tensor booleano que indica si la respuesta textual es limpia). La generación usa el prompt `age_integer_v1`, decodificación greedy, un máximo de 8 tokens nuevos y pesos en bfloat16. La edad se extrae como el primer entero de la respuesta; si no aparece ningún número, se cuenta como fallo y no se puntúa.

El modelo base Qwen3-VL-2B-Instruct pertenece a la familia Qwen3-VL descrita en Bai et al. (arXiv:2511.21631, 2025). No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO en el modelo base. Los datos de entrenamiento del wrapper están explícitamente sin revelar. La innovación técnica del wrapper es de ingeniería de empaquetado: interfaz tipada, carga de pesos externos por commit y un conjunto de fidelidad con tolerancias estrictas (`age:years` con atol=0, rtol=0).

## Capacidades

- Estimación de edad a partir de un recorte facial alineado, devolviendo un entero de años.
- Salida auxiliar `text:clean` que indica si la respuesta textual generada es limpia (booleano).
- Inferencia zero-shot sin fine-tuning específico sobre la tarea de edad.
- Generación de texto multimodal heredada del modelo base Qwen3-VL-2B-Instruct (no documentada en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información proporcionada.
- Capacidades multilingües: no disponible.
- No se documenta modo thinking, visión general, audio ni otras capacidades especiales en la información proporcionada.

## Casos de uso

- Moderación de edad en plataformas: el wrapper devuelve un entero de años a partir del recorte facial, lo que permite clasificar contenido por franjas de edad en pipelines automatizados, aunque con la cautela de que es zero-shot y sin garantías de precisión.
- Preprocesado en sistemas de verificación de edad: como primera estimación en un flujo que luego aplique un modelo especializado o revisión humana, dado que el coste computacional de un 2B es bajo.
- Investigación sobre sesgos en estimación de edad: el wrapper ofrece una interfaz reproducible (prompt fijo, greedy, 8 tokens) que facilita comparar respuestas del VLM base entre dispositivos y versiones de librería.
- Prototipado rápido de demos de análisis facial: la API `tysirai.load("hf://tysirai/Qwen3-VL-2B-Age@v1")` permite integrar la estimación en notebooks o demos sin gestionar pesos manualmente.
- Evaluación de fidelidad de wrappers: el conjunto `fidelity` con atol=0 y rtol=0 sirve como caso de prueba para verificar que un despliegue reproduce exactamente las salidas del autor en cuda.
- Filtrado previo en datasets de imágenes: usar `text:clean` para descartar respuestas malformadas antes de un etiquetado posterior, reduciendo ruido en anotaciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un conjunto de fidelidad (`fidelity`) con tolerancias `age:years` atol=0, rtol=0, sin métricas de error (MAE, exactitud por franja, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 2B en bfloat16 se sitúa típicamente en el rango de 4-6 GB, pero no se confirma en la ficha.
- GPU recomendadas: no disponible; la model card menciona que las salidas de fidelidad se produjeron en cuda.
- Cabe en GPU consumer: no confirmado en la información proporcionada.
- Opciones de despliegue: la librería `tysirai` (API `tysirai.load`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-Age | 2B (base) | no disponible | Edad facial zero-shot | Apache-2.0 | Hugging Face (wrapper, 0 descargas) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | VLM general | Apache-2.0 | Hugging Face (modelo base) |
| Qwen3-VL (familia) | no disponible | no disponible | VLM general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El wrapper es zero-shot: no hay fine-tuning específico para estimación de edad, por lo que la precisión esperada es la del VLM base ante una tarea de regresión numérica.
- La edad se extrae como el primer entero de la respuesta; respuestas sin número se cuentan como fallo y no se puntúan, lo que puede inflar métricas si no se reporta la tasa de fallos.
- La fidelidad se midió en cuda sobre caras dibujadas; un VLM puede responder de forma distinta en otro dispositivo o versión de librería.
- Los datos de entrenamiento están sin revelar (undisclosed), lo que impide auditar sesgos demográficos, de género o de etnia en la estimación de edad.
- Riesgo de alucinación: al ser un modelo generativo, puede producir edades plausibles pero incorrectas, especialmente en rostros con oclusión, baja resolución o iluminación adversa.
- La entrada debe ser el recorte facial alineado del prefijo del protocolo; otros encuadres pueden degradar la salida.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías de precisión hace desaconsejable su uso como único criterio en decisiones sensibles (verificación de edad, acceso a servicios).
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Commit de pesos externos: `89644892e4d85e24eaac8bacfd4f463576704203`
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631, 2025 (https://arxiv.org/abs/2511.21631)
