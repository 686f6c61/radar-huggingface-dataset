# ThakiCloud/SKILLRET-Edge-109M-int3-g32

## Resumen

SKILLRET-Edge-109M-int3-g32 es un bi-encoder de 109,5 millones de parámetros desarrollado por ThakiCloud para una tarea muy concreta: la recuperación de habilidades (skill retrieval) en agentes. Dado un catálogo de habilidades descritas en lenguaje natural y una petición del usuario, el modelo selecciona la habilidad adecuada. Deriva por destilación de conocimiento del modelo docente ThakiCloud/SKILLRET-Embedding-0.6B y está pensado para ejecutarse en CPU junto al propio agente, sin necesidad de GPU.

La variante que nos ocupa aplica cuantización de pesos por grupos (int3, tamaño de grupo 32, asimétrica min/max) y reduce el artefacto empaquetado a 54,7 MB, frente a los 219 MB de la versión fp16. Según la model card, mantiene un NDCG@10 de 77,10 en el conjunto de test público de SkillRet (4.392 consultas y 6.006 habilidades), lo que supone un 98,2 % del rendimiento del modelo fp16 y apenas 2,08 puntos por debajo.

Su relevancia actual reside en la especialización extrema y en el formato de despliegue: es un modelo que no generaliza (colapsa en corpus ajenos como NFCorpus o SciFact) pero que ofrece una relación calidad/tamaño muy competitiva para una función acotada dentro de pipelines de agentes en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder tipo BERT (sentence-transformers), pooling CLS, embeddings L2-normalizados |
| Parametros totales | 109.482.240 (109,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_length=256 en evaluacion (no se especifica el maximo arquitectonico) |
| Tipos de cuantizacion | int3 por grupos (g32), asimetrica min/max, escalas y puntos cero en fp16; tambien disponible la variante fp16 e int4/g16 e int3/g16 en la familia |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (valores des-cuantizados a fp16) y model-int3-g32.bin (payload empaquetado real, 54,680 MB) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en BERT que codifica consultas y descripciones de habilidades de forma independiente, generando embeddings normalizados que se comparan por similitud coseno. El pooling es CLS. Se entrenó por destilación de conocimiento desde ThakiCloud/SKILLRET-Embedding-0.6B (NDCG@10 de 78,48 en el mismo split), con un peso de destilación kd_weight=0,7, una función de pérdida InfoNCE multi-positiva sobre 1 a 3 ejemplos dorados por consulta, 12 épocas y un schedule coseno. La época se seleccionó sobre un holdout disjunto por habilidad, sin tocar el split de test.

La innovación principal no está en la arquitectura sino en el esquema de compresión: cuantización asimétrica por grupos de tamaño 32 con escalas y puntos cero en fp16, análoga a la estructura de bloques Q4_K/Q8_0 de GGUF. El repositorio entrega dos artefactos: un safetensors con los valores des-cuantizados a fp16 (que es el que produce la puntuación reportada, ejecutando aritmética fp32) y el binario empaquetado real de 54,680 MB. La model card advierte que la ruta safetensors no usa kernels enteros, por lo que las latencias medidas no corresponden a velocidad de INT3; enrutar los pesos empaquetados por un kernel INT real (llama.cpp, ONNX Runtime) queda sin medir.

## Capacidades

- Recuperación de habilidades para agentes: selecciona la habilidad adecuada de un catálogo a partir de una petición en lenguaje natural.
- Generación de embeddings de frases para búsqueda semántica y retrieval denso.
- Codificación de consultas sin prefijo de instrucción (contrato registrado en query_prefix.json).
- Similitud coseno sobre embeddings L2-normalizados, apta para índices vectoriales.
- Ejecución en CPU: diseñado para correr junto al agente en dispositivos sin GPU.
- Capacidad monolingüe: solo inglés.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión ni audio; es exclusivamente un modelo de representación.

## Casos de uso

- Enrutamiento de habilidades en agentes locales: el agente recibe una petición del usuario, codifica la consulta con el modelo y busca en un índice de descripciones de habilidades para invocar la herramienta correcta. Los 54,7 MB permiten empaquetarlo dentro del propio binario del agente.
- Selección de herramientas en asistentes de escritorio sin conexión: al ejecutarse en CPU, permite que un asistente local elija entre decenas o cientos de funciones registradas sin depender de la nube.
- Filtrado previo en pipelines RAG de agentes: se usa como primera etapa de recuperación sobre un catálogo grande de skills, dejando la verificación final a un LLM generador.
- Automatización de flujos de trabajo con catálogos extensos: con 6.006 habilidades evaluadas en el split de test, el modelo está calibrado para catálogos de miles de entradas, útil en plataformas de integración que exponen muchas acciones.
- Indexación y búsqueda en dispositivos de borde: su tamaño reducido encaja en entornos con memoria limitada donde un embedder general de 0,6B no cabría.
- Evaluación comparativa de sistemas de skill retrieval: sirve como línea base reproducible sobre el split público de SkillRet (4.392 consultas / 6.006 habilidades) para medir mejoras de otras estrategias.
- Enrutamiento de consultas en sistemas de soporte técnico interno: mapear la petición del empleado a la habilidad o procedimiento documentado correspondiente dentro de una base de conocimiento acotada.

## Benchmarks y rendimiento

Resultados sobre el split de test público de ThakiCloud/SKILLRET (4.392 consultas / 6.006 habilidades), métrica NDCG@10:

| Variante | Tamano en disco | NDCG@10 | vs docente |
|---|---|---|---|
| SKILLRET-Embedding-0.6B (docente) | 1191,6 MB | 78,48 | — |
| fp16 | 219,0 MB | 79,18 ± 0,42 | 100,9 % |
| int4 / g16 | 82,0 MB | 79,21 ± 0,42 | 100,9 % |
| int3 / g16 | 68,4 MB | 78,04 ± 0,44 | 99,4 % |
| int3 / g32 | 54,7 MB | 77,10 ± 0,44 | 98,2 % |

Frente a fp16, la variante int3/g32 pierde 2,08 puntos porcentuales con un archivo 4,0 veces menor. El error estándar del split es de aproximadamente ±0,45, por lo que diferencias inferiores a 1 punto no deben interpretarse como rankings. En corpus ajenos el modelo colapsa: 5,81 en NFCorpus y 49,72 en SciFact, frente a rangos de 31 a 39 y de 64 a 78 para embedders generalistas de tamaño similar o menor.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el binario empaquetado ocupa 54,680 MB y la versión safetensors en fp16 unos 219 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU consumer (RTX 4090, etc.) puede ejecutarlo, pero no es el objetivo.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos de borde con memoria suficiente para el runtime de sentence-transformers.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference (etiqueta endpoints_compatible). La model card menciona llama.cpp y ONNX Runtime como vías para kernels INT reales, aún sin medir.
- Latencia y throughput: no se publican cifras concretas en la información disponible; la model card indica que las latencias medidas usan aritmética fp32 y no representan velocidad de kernel entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 en SkillRet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKILLRET-Edge-109M-int3-g32 | 109,5 M | 256 (evaluacion) | 77,10 | Apache 2.0 | Hugging Face |
| SKILLRET-Edge-109M (fp16) | 109,5 M | 256 (evaluacion) | 79,18 | Apache 2.0 | Hugging Face |
| SKILLRET-Embedding-0.6B (docente) | 0,6 B | no disponible | 78,48 | no disponible | Hugging Face |
| Embedders generalistas de tamano similar o menor | no disponible | no disponible | 5,81 (NFCorpus) / 49,72 (SciFact) | no disponible | no disponible |

La comparación con embedders generalistas solo está documentada en corpus ajenos, donde el modelo especializado pierde de forma clara; no hay datos de esos modelos en el split de SkillRet.

## Limitaciones y advertencias

- Especialización extrema: no generaliza fuera de skill retrieval; su rendimiento en NFCorpus (5,81) y SciFact (49,72) es muy inferior al de embedders generalistas.
- Solo inglés; no se declara soporte multilingüe.
- Riesgo de alucinación de relevancia: al ser un modelo de recuperación, puede devolver habilidades incorrectas como candidatas; conviene validar con una etapa posterior.
- El contrato de prefijo de consulta debe mantenerse idéntico en entrenamiento y evaluación: la model card documenta un desvío de +8,84 puntos porcentuales por un desajuste de prefijo y un falso resultado en el que la cuantización parecía superar a fp16.
- El safetensors entregado ejecuta aritmética fp32, no kernels enteros; el ahorro de tamaño es real (54,680 MB empaquetados) pero la ganancia de velocidad no está medida.
- La partición de 4.997 consultas / 6.660 habilidades citada en la model card de los modelos de referencia no está en el dataset público; no deben convertirse cifras entre ambas particiones.
- Diferencias inferiores a 1 punto en NDCG@10 no son significativas dado el error estándar de ±0,45.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M-int3-g32
- Modelo base: https://huggingface.co/ThakiCloud/SKILLRET-Edge-109M
- Modelo docente: https://huggingface.co/ThakiCloud/SKILLRET-Embedding-0.6B
- Dataset: https://huggingface.co/datasets/ThakiCloud/SKILLRET
- Blog de ingeniería (inglés): https://thakicloud.com/tech-blog/en/llmops/skillret-small-family-cpu-skill-retrieval/
- Blog de ingeniería (coreano): https://thakicloud.com/tech-blog/ko/llmops/skillret-small-family-cpu-skill-retrieval/
- Paper de referencia (arXiv 2605.05726): https://arxiv.org/abs/2605.05726
- Paper de referencia (arXiv 2609.16391): https://arxiv.org/abs/2609.16391
