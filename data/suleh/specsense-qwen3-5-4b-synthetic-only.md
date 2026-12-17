# suleh/specsense-qwen3.5-4b-synthetic-only

## Resumen

SpecSense 4B synthetic-only (run A) es un adaptador LoRA de tipo ablation desarrollado por suleh sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es la extraccion de atributos de producto y la comprension de consultas de comprador en el dominio del comercio electronico. El adaptador se ha entrenado exclusivamente con 3.900 consultas sinteticas etiquetadas por reglas, sin ninguna consulta real de marketplace, lo que lo convierte en la variante de control para medir la contribucion del dato real frente al sintetico.

El modelo se distribuye como adaptador PEFT (formato safetensors) de unos 0,2 GB, con rango LoRA 32 y alpha 64 aplicado sobre las proyecciones q, k, v, o, gate, up y down del transformer base. El entrenamiento se realizo con Adaption AutoScientist en modo instruction tuning durante 2 iteraciones, usando en la mejor iteracion una tasa de aprendizaje de 1e-4, 4 epocas y programacion coseno. La win rate maxima frente al modelo base en su propio conjunto de validacion fue de 0,822.

Su relevancia es metodologica: permite aislar el efecto de los datos sinteticos frente a los datos reales de marketplace en una tarea concreta de e-commerce, y sirve como referencia para decidir si merece la pena invertir en anotacion real o si el pipeline sintetico es suficiente. No esta pensado para uso en produccion, sino para comparacion experimental con el adaptador principal SpecSense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA ocupa 0,2 GB en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador LoRA en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. La configuracion LoRA utiliza rango 32 y alpha 64 sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del bloque feed-forward (gate, up, down), lo que cubre tanto la mezcla de informacion entre tokens como la transformacion no lineal por posicion.

El entrenamiento se llevo a cabo con Adaption AutoScientist en modo instruction tuning, con 2 iteraciones de busqueda. La mejor iteracion empleo una tasa de aprendizaje de 1e-4, 4 epocas y un scheduler coseno. El conjunto de entrenamiento son 3.900 consultas sinteticas etiquetadas mediante reglas, sin consultas reales de marketplace; esta restriccion es precisamente el eje del experimento de ablation. La win rate maxima alcanzada frente al modelo base en el conjunto de validacion propio fue de 0,822. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de atributos de producto a partir de consultas de comprador en texto libre.
- Comprension de consultas de e-commerce (normalizacion, interpretacion de intencion de busqueda).
- Instruction tuning orientado a tareas de esquema fijo, con prompt definido en `specsense/schema.py`.
- Carga mediante `AutoModelForImageTextToText` y `PeftModel.from_pretrained`, con `enable_thinking=False` segun la model card.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B (generacion de texto, razonamiento, codigo y multilingueismo), aunque el adaptador no las refuerza de forma especifica.
- Soporte de tool calling y agentes: no documentado en la informacion disponible para este adaptador.

## Casos de uso

- Evaluacion comparativa de datos sinteticos frente a reales: este adaptador sirve como linea base de ablation para medir cuanto aporta el dato real de marketplace frente a las 3.900 consultas sinteticas etiquetadas por reglas. Es su proposito principal y el unico recomendado por el autor.
- Analisis de sensibilidad al dominio en pipelines de extraccion de atributos: permite cuantificar la degradacion o mejora al cambiar la distribucion de consultas (sintetica frente a real) sin tocar la arquitectura ni el modelo base.
- Prototipado rapido de extraccion de atributos en catalogo: al ser un adaptador de 0,2 GB sobre un base de 4B, se puede cargar y descargar en entornos de investigacion para probar esquemas de atributos antes de entrenar una version definitiva.
- Investigacion academica sobre anotacion sintetica: util para estudios que comparan coste de anotacion humana frente a generacion sintetica con etiquetado por reglas en tareas de comprension de consultas.
- Validacion de infraestructura PEFT: sirve como caso de prueba para verificar que el pipeline de carga (`AutoModelForImageTextToText` + `PeftModel.from_pretrained`) y el formato de prompt de `specsense/schema.py` funcionan correctamente antes de desplegar el adaptador principal.
- Referencia interna de calidad: la win rate de 0,822 frente al base en su propio conjunto de validacion permite fijar un umbral minimo de aceptacion para futuras iteraciones del adaptador principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico reportado es la win rate maxima de 0,822 frente al modelo base en el conjunto de validacion propio del adaptador. La model card indica que las puntuaciones de ambos adaptadores sobre los dos conjuntos de test estan en la model card del modelo principal y en el repositorio del proyecto, pero esos valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 4B en precision fp16 requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB; el adaptador LoRA anade un sobrecoste minimo (0,2 GB en disco, menos en memoria).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, cabria esperar funcionamiento en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en GPUs de datacenter (A100, H100), pero el autor no lo documenta.
- Cabe en GPU consumer: previsiblemente si, en funcion de la cuantizacion del modelo base; no confirmado en la informacion disponible.
- Opciones de despliegue: carga via PEFT (`AutoModelForImageTextToText` + `PeftModel.from_pretrained`), segun la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecSense 4B synthetic-only (run A) | Base 4B + LoRA r32 | No disponible | Win rate 0,822 frente al base en validacion propia | Apache-2.0 | Hugging Face (suleh/specsense-qwen3.5-4b-synthetic-only) |
| SpecSense 4B (adaptador principal) | Base 4B + LoRA | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (suleh/specsense-qwen3.5-4b) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base del adaptador | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos suficientes para comparar con otros adaptadores de extraccion de atributos de e-commerce de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador de ablation: el propio autor recomienda usar el modelo principal salvo que se este comparando explicitamente ambas variantes.
- Entrenado solo con 3.900 consultas sinteticas etiquetadas por reglas, sin consultas reales de marketplace; es esperable un sesgo hacia la distribucion sintetica y una generalizacion limitada a consultas reales.
- Riesgo de alucinacion en la extraccion de atributos no presente en la informacion disponible; no se documentan tasas de error ni evaluaciones de fidelidad.
- La longitud de contexto no esta documentada en la informacion disponible; depende del modelo base.
- Los idiomas soportados no estan documentados; el entrenamiento se realizo sobre un dataset sintetico cuyo idioma no se especifica.
- Licencia Apache-2.0, igual que el modelo base, por lo que no hay restricciones adicionales conocidas para uso comercial del adaptador; las condiciones del modelo base deben verificarse por separado.
- Requiere `enable_thinking=False` y el prompt de `specsense/schema.py`; usar otro formato de prompt puede degradar el rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan resultados de benchmarks publicos ni comparativas con modelos de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suleh/specsense-qwen3.5-4b-synthetic-only
- Modelo principal SpecSense: https://huggingface.co/suleh/specsense-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/suleh/specsense-buyer-queries
- Repositorio del proyecto: no disponible (la model card lo menciona sin enlace)
- Paper, blog o demo: no disponibles
