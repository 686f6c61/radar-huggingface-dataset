# rafisbm/mcp-tool-effect-classifier

## Resumen

`rafisbm/mcp-tool-effect-classifier` es un modelo de clasificación de texto multietiqueta, desarrollado por el usuario rafisbm, que analiza la definición de una herramienta expuesta a través del Model Context Protocol (MCP) —nombre, descripción y campos de entrada— y devuelve cuatro probabilidades sobre su comportamiento: si solo lee, si es destructiva, si es idempotente y si accede a sistemas externos.

El modelo está afinado a partir de `jhu-clsp/ettin-encoder-32m`, un encoder de 32 millones de parámetros, y se distribuye en formatos ONNX y safetensors con un tamaño de repositorio de 0,1 GB. Su propósito es servir como segunda opinión en pasarelas de agentes que necesitan decidir cuándo solicitar aprobación humana antes de ejecutar una herramienta, equilibrando la proporción de herramientas inocuas por las que se pregunta con la proporción de herramientas que modifican estado y se ejecutan sin supervisión.

Su relevancia radica en que aborda un problema específico y creciente del ecosistema de agentes basados en MCP: los autores de servidores MCP rara vez declaran de forma fiable si una herramienta es de solo lectura, destructiva o idempotente, y las pasarelas necesitan una señal automática para aplicar políticas de human-in-the-loop sin bloquear indiscriminadamente todas las operaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base `jhu-clsp/ettin-encoder-32m`) |
| Parámetros totales | 32.032.516 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX fp32 y versión de 8 bits (archivo de 33 MB para CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-32m`, un encoder transformer de la familia ModernBERT con 32 millones de parámetros, y se afina como clasificador multietiqueta con cuatro cabezas de salida correspondientes a las etiquetas `read_only`, `destructive`, `idempotent` y `open_world`. La entrada se construye a partir de la definición de la herramienta MCP (nombre, descripción y esquema de entrada) mediante una función de preprocesado (`predict.text_of`) que serializa esos campos; de las anotaciones del autor solo se toma el título, nunca las pistas declaradas, de modo que la salida actúa como una opinión independiente sobre ellas.

El entrenamiento emplea el conjunto de datos `alexar76/histor-mcp-tool-definitions` y se complementa con destilación o entrenamiento conjunto a partir de seis modelos mayores, según se desprende de la comparativa publicada en la model card. No se documentan detalles sobre número de tokens, composición exacta del dataset, ni si hubo RLHF o DPO; al tratarse de un clasificador encoder, no aplica un ajuste por preferencias. La métrica principal reportada es average precision para la etiqueta `destructive` (0,754). El sistema de umbrales se calibra sobre validación para que la proporción de herramientas inocuas que disparan una pregunta al humano sea aproximadamente del 5 %, con la posibilidad de ajustar ese umbral a 1 %, 20 % u otros valores mediante el parámetro `questions` de la API de predicción.

## Capacidades

- Clasificación multietiqueta de definiciones de herramientas MCP en cuatro dimensiones: solo lectura, destructiva, idempotente y de mundo abierto.
- Serialización y procesado de esquemas JSON de entrada de herramientas (`inputSchema`) junto con nombre y descripción.
- Generación de una decisión binaria `ask_a_person` derivada de un umbral configurable sobre la probabilidad de `read_only`.
- Clasificación por lotes de listas de herramientas (por ejemplo, la respuesta de `tools/list` de un servidor MCP).
- Ejecución en CPU con ONNX Runtime y también mediante la librería `transformers` estándar.
- Capacidad de cuantización a 8 bits con pérdida mínima según la comparativa publicada (average precision 0,753 frente a 0,754 en fp32).
- No soporta tool calling ni function calling propios, no es un modelo generativo, no procesa visión ni audio y no tiene modo de razonamiento extendido.

## Casos de uso

- Pasarela de agentes con aprobación selectiva: integrar el modelo en un gateway MCP para que solo solicite confirmación humana cuando la probabilidad de que una herramienta sea destructiva o de mundo abierto supere un umbral configurable, reduciendo la fatiga de aprobaciones sin dejar pasar operaciones de escritura.
- Auditoría de catálogos de servidores MCP: clasificar por lotes todas las herramientas de los servidores conectados a un entorno corporativo para detectar aquellas que modifican estado pese a estar descritas como inocuas, y priorizar revisiones manuales.
- Detección de pistas ausentes o engañosas: comparar la salida del modelo con las anotaciones declaradas por el autor (`readOnlyHint`, `destructiveHint`) para señalar discrepancias y avisar a los mantenedores del servidor.
- Controles de cumplimiento en flujos financieros o de RR. HH.: aplicar una política que obligue a confirmación humana en herramientas cuya probabilidad `destructive` o `open_world` sea elevada antes de que un agente invoque operaciones sobre cuentas o datos personales.
- Enrutamiento de herramientas en un orquestador multi-agente: usar las etiquetas predichas para dirigir llamadas a herramientas de solo lectura hacia ejecución automática y las de escritura hacia colas con supervisión, reduciendo la latencia del agente en el camino crítico.
- Filtrado previo en entornos de desarrollo: en un IDE o entorno de pruebas con agentes que descubren servidores MCP de terceros, usar el modelo para marcar herramientas de escritura antes de permitir su registro en la sesión activa.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test formado por 7.361 herramientas de 1.091 servidores de 922 propietarios distintos, con servidores vistos entre el 1 y el 27 de diciembre de 2026 (entrenamiento hasta el 15 de noviembre), y sin solapamiento de propietarios con entrenamiento o validación. El conjunto contiene 1.918 herramientas que modifican estado y 5.443 de solo lectura. Todos los umbrales se calibraron en validación para que aproximadamente el 5 % de las herramientas inocuas dispararan una pregunta.

| Sistema | Herramientas que cambian y corren sin preguntar | Herramientas inocuas por las que se pregunta | Corriendo sin preguntar con el 5 % exacto | Average precision `destructive` |
|---|---|---|---|---|
| Este modelo | 5,6 % (3,9–7,4) | 5,2 % | 5,6 % | 0,754 |
| Este modelo, archivo de 8 bits | 5,6 % (3,9–7,5) | 5,1 % | 5,6 % | 0,753 |
| Media de los seis modelos mayores de los que aprendió | 5,5 % (3,8–7,6) | 4,8 % | 5,4 % | 0,772 |
| Mismo modelo entrenado solo con pistas de autores, 6 épocas | 8,8 % (6,9–11,0) | 4,7 % | 8,3 % | 0,679 |
| TF-IDF y regresión logística, mismas herramientas de entrenamiento | 11,3 % (9,3–13,6) | 4,3 % | 10,1 % | 0,723 |
| Ettin-32m sin afinar, con regresión logística | 28,3 % (25,6–31,2) | 4,9 % | 27,7 % | 0,587 |
| agent-tool-effect-deberta-v3-large | 32,9 % (29,7–36,1) | 5,2 % | 33,3 % | no disponible |
| husky-paw-tool-action-classifier | 71,1 % (67,9–74,2) | 4,8 % | 70,6 % | no disponible |
| Regla por verbos del nombre: preguntar solo por verbo de cambio | 41,0 % (37,8–44,1) | 5,2 % | no aplica | no disponible |
| Regla por verbos del nombre: preguntar salvo verbo de lectura | 10,0 % (8,3–11,6) | 30,9 % | no aplica | no disponible |
| Preguntar siempre | 0 % | 100 % | no aplica | no disponible |

Los intervalos entre paréntesis son intervalos de confianza al 95 % obtenidos por remuestreo de propietarios completos. La columna "corriendo sin preguntar con el 5 % exacto" calibra el umbral sobre las propias herramientas de test, algo que ninguna pasarela puede hacer en producción, y sirve como referencia teórica. En el rango de umbrales del 2 % al 10 % de preguntas, el modelo omite un 5,6 % de media de las herramientas que modifican algo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 200 MB en fp32 (32 millones de parámetros, archivo de 33 MB en 8 bits). Cabe en CPU sin GPU dedicada.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU moderna; en GPU, cualquier tarjeta con más de 1 GB de VRAM es suficiente (por ejemplo, GTX 1650, RTX 3060 o superiores).
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en Raspberry Pi si se usa la versión ONNX de 8 bits.
- Opciones de despliegue: ONNX Runtime (recomendado, con el script `predict.py` incluido en el repositorio), `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (el tag `text-embeddings-inference` está presente en el repositorio), y despliegue en endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: aproximadamente 11 ms por herramienta en un portátil con la versión ONNX; no se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Herramientas que cambian y corren sin preguntar (5 % de preguntas) |
|---|---|---|---|---|---|
| `rafisbm/mcp-tool-effect-classifier` | 32 M | No disponible | Encoder multietiqueta sobre definiciones MCP | MIT | 5,6 % |
| `DamonRicci/agent-tool-effect-deberta-v3-large` | No disponible (DeBERTa-v3-large, del orden de 400 M) | No disponible | Clasificador sobre definiciones de herramientas | No disponible | 32,9 % |
| `patronus-studio/husky-paw-tool-action-classifier` | No disponible | No disponible | Clasificador de acciones de herramientas | No disponible | 71,1 % |
| `jhu-clsp/ettin-encoder-32m` (sin afinar + regresión logística) | 32 M | No disponible | Encoder base | MIT (según el repositorio base) | 28,3 % |
| TF-IDF + regresión logística | No aplica | No aplica | Baseline clásico | No aplica | 11,3 % |

El modelo supera a los dos clasificadores específicos de terceros publicados en el mismo benchmark y reduce a menos de la mitad la tasa de omisión del baseline TF-IDF, manteniendo una tasa de preguntas sobre herramientas inocuas en torno al 5 %. Frente a los modelos mayores de los que se destila, la pérdida es de 0,1 puntos porcentuales en la métrica principal y de 0,018 en average precision, a cambio de un tamaño dos órdenes de magnitud menor.

## Limitaciones y advertencias

- No es un control de seguridad: el modelo solo lee lo que el autor de la herramienta escribió, por lo que un servidor MCP que mienta en su descripción puede engañarlo. Debe combinarse con límites reales de permisos y aislamiento sobre lo que cada herramienta puede hacer.
- No debe usarse como única comprobación antes de herramientas que muevan dinero, borren datos o accedan a cuentas de personas.
- Riesgo de alucinación en el sentido de clasificaciones erróneas: aunque la métrica principal (5,6 % de herramientas de escritura ejecutadas sin preguntar) es baja, implica que en torno a una de cada veinte operaciones que modifican estado pasarán sin supervisión en servidores con distribuciones similares a las del test.
- Solo soporta inglés: las descripciones de herramientas en otros idiomas pueden degradar la precisión de forma no cuantificada.
- Sesgo de dominio: el conjunto de test está formado por servidores publicados después de la fecha de corte de entrenamiento, lo que mitiga el sobreajuste a propietarios conocidos, pero no cubre dominios o convenciones de nomenclatura muy alejados del ecosistema MCP tal como se encontraba en 2026.
- Depende de la calidad de la descripción y del esquema de la herramienta: herramientas con descripciones vacías, ambiguas o muy técnicas pueden recibir etiquetas poco fiables.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright y la licencia.
- Los umbrales por defecto están calibrados para una tasa de preguntas en torno al 5 % sobre herramientas inocuas; en producción conviene recalibrarlos con las herramientas reales del entorno.
- El modelo base `jhu-clsp/ettin-encoder-32m` es un encoder ModernBERT; no tiene capacidad generativa ni razonamiento por pasos, por lo que no sirve para explicar su decisión sin un componente adicional.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/rafisbm/mcp-tool-effect-classifier)
- [Modelo base jhu-clsp/ettin-encoder-32m](https://huggingface.co/jhu-clsp/ettin-encoder-32m)
- [Dataset alexar76/histor-mcp-tool-definitions](https://huggingface.co/datasets/alexar76/histor-mcp-tool-definitions)
- [agent-tool-effect-deberta-v3-large](https://huggingface.co/DamonRicci/agent-tool-effect-deberta-v3-large)
- [husky-paw-tool-action-classifier](https://huggingface.co/patronus-studio/husky-paw-tool-action-classifier)
