# Swarneil19/Eigenseed-Story-30M

## Resumen

Eigenseed Story 30M es un modelo de lenguaje causal de 29.499.904 parámetros entrenado desde cero por Swarneil19 para la generación y continuación de cuentos cortos en inglés. Se entrenó sobre el dataset TinyStories de Ronen Eldan y posteriormente se afinó para dar más peso a las acciones que resuelven problemas dentro de la narración.

Con 512 tokens de contexto, el modelo está diseñado para ejecutarse en CPU en FP32, con un repositorio de 0,1 GB y un adaptador propio de Transformers con clases Python personalizadas. Se distribuye como checkpoint experimental D65-W junto con el tokenizador D37, con licencia MIT.

Su relevancia actual es la de un modelo de investigación pequeño, reproducible y de bajo coste, útil como referencia para estudiar entrenamiento desde cero, decodificación local y evaluación cualitativa de coherencia narrativa en modelos de decenas de millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), con clases Python personalizadas |
| Parámetros totales | 29.499.904 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (ejecución documentada en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal orientada a text-generation, implementada mediante un adaptador de Transformers que utiliza clases Python personalizadas y requiere `trust_remote_code=True`. Los pesos se almacenan en safetensors y el repositorio ocupa 0,1 GB, lo que coincide con los cerca de 118 MB que descarga la demo Story Studio.

El entrenamiento se realizó desde cero sobre las historias en inglés de TinyStories (`roneneldan/TinyStories`), seguido de un ajuste fino destinado a aumentar el peso de las acciones que resuelven problemas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. El tokenizador asociado es el denominado D37 y el checkpoint publicado es D65-W (v0.2.0, experimental).

## Capacidades

- Generación de texto narrativo en inglés a partir de una frase de apertura, sin roles de chat ni instrucciones.
- Continuación de cuentos con coherencia gramatical alta: 131 de 144 continuaciones evaluadas pasaron el criterio de gramática.
- Cierre natural de historias: 127 de 144 continuaciones obtuvieron un final considerado natural.
- Mantenimiento parcial de relevancia y de consistencia de entidades a lo largo de la continuación.
- Decodificación configurable con temperatura, top-p, semilla y límite de tokens (`cap`), tanto en modo greedy (temperatura 0) como estocástico.
- Ejecución local en CPU en FP32 con un hilo configurado (`torch.set_num_threads(1)`), mediante el script `generate.py` o mediante el adaptador de Transformers (`continue_text`).
- Runtime alternativo en C++17 y aplicación web offline Story Studio.
- No dispone de tool calling, function calling, capacidades multimodales, audio, visión ni modo de razonamiento extendido.

## Casos de uso

- Generación de cuentos infantiles cortos: dada una frase inicial como "A snail found a boot.", el modelo produce una continuación de hasta 128 tokens con temperatura y top-p controlados, adecuada para prototipos de contenido narrativo en inglés.
- Aplicaciones educativas offline: el paquete Story Studio incluye el modelo y se ejecuta íntegramente en el navegador del escritorio, sin conexión, lo que permite usarlo en aulas o entornos sin red.
- Investigación en entrenamiento desde cero: al ser reproducible con una revisión fijada y un entorno Python 3.12, sirve para estudiar el efecto del ajuste fino en la resolución de problemas narrativos.
- Evaluación de decodificación especulativa o comparativa de estrategias de muestreo: con `temperature`, `top-p`, `seed` y `cap` expuestos, es útil para comparar salidas con la misma semilla en distintos runtimes.
- Desarrollo de runtimes de inferencia ligeros: el modelo acompaña a un runtime C++17 y a un decodificador standalone en PyTorch, por lo que sirve como banco de pruebas para implementaciones de bajo consumo en CPU.
- Demostraciones interactivas en espacios de Hugging Face: la demo Story Studio descarga unos 118 MB y verifica el modelo antes de ejecutarlo en el cliente, útil para mostrar generación local sin servidor.
- Prototipado de asistentes de escritura creativa muy acotados: puede completar aperturas de escenas cortas en inglés, siempre que no se espere resolución fiable de problemas concretos.

## Benchmarks y rendimiento

Evaluación cualitativa con un juez ChatGPT a ciegas sobre 144 aperturas (48 problemas prácticos, 48 situaciones sociales y 48 escenas de seguimiento de objetos), una continuación por apertura:

| Criterio | Resultado |
|---|---|
| Gramática correcta | 131 de 144 |
| Final natural | 127 de 144 |
| Relevancia mantenida | 99 de 144 |
| Consistencia de entidades | 45 de 144 |
| Problema resuelto | 19 de 144 |
| Todos los requisitos cumplidos | 14 de 144 |

De las 127 continuaciones con final natural, 108 dejaron el problema original sin resolver. El objetivo de desarrollo era de 96 historias utilizables; una evaluación anterior del mismo checkpoint sobre el mismo panel obtuvo 17. Los resultados proceden de un conjunto de desarrollo reutilizado con calificación por IA, sin conjunto de test sellado ni validación humana independiente.

Predicción de texto (bits por byte léxicos sobre 1.024 historias de desarrollo, 831.400 bytes UTF-8, excluyendo marcadores de fin):

| Modelo | BPB |
|---|---|
| Baseline bigram | 1,275041 |
| Foundation halfway | 0,437505 |
| Foundation final | 0,397047 |
| Story 30M (D65-W) | 0,405014 |

## Requisitos de hardware

- VRAM estimada: no aplica en el flujo documentado; ejecución en CPU en FP32 con unos 118 MB de descarga.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU y no se documentan requisitos de GPU.
- GPU de consumo: no se documentan pruebas en RTX 4090, RTX 3090 u otras; el caso de uso oficial es CPU.
- Despliegue: `generate.py` con PyTorch, adaptador de Transformers con `trust_remote_code=True`, runtime C++17 y aplicación Story Studio en navegador de escritorio.
- Latencia y throughput: no disponibles. El vídeo de demostración de 22 segundos reproduce el primer párrafo de una generación local ralentizada para su lectura.
- Restricciones de ejecución: el adaptador de Transformers soporta una única secuencia sin padding a la vez en CPU en FP32, con `torch.set_num_threads(1)` en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Eigenseed Story 30M | 29.499.904 | 512 tokens | MIT | Hugging Face, GitHub, runtime C++17 | Entrenado desde cero sobre TinyStories, evaluación solo con juez IA |
| Modelos TinyStories de referencia | No disponible en la información | No disponible | No disponible | No disponible | El autor no publica comparación directa con otros modelos |
| Foundation halfway / Foundation final (del autor) | No disponible | No disponible | No disponible | No disponible | Referencias internas de BPB: 0,437505 y 0,397047 frente a 0,405014 |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría en parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo alto de no resolver el problema planteado: en la evaluación, 108 de las 127 continuaciones con final natural dejaron el problema sin resolver; solo 14 de 144 cumplieron todos los criterios.
- Inconsistencia de entidades: únicamente 45 de 144 continuaciones mantuvieron la consistencia de entidades.
- Alucinación narrativa: en el ejemplo del dragón miedoso al fuego, la historia afirma que superó su miedo sin que llegue a enfrentarse al fuego.
- Contexto muy limitado: 512 tokens, insuficiente para relatos largos o conversaciones multi-turno.
- Solo inglés: no hay soporte multilingüe documentado.
- No admite roles de chat ni instrucciones: espera una apertura en texto plano; usar formatos conversacionales degrada la salida.
- Evaluación no concluyente: conjunto de desarrollo reutilizado, juez IA sin nombre de modelo y ausencia de test sellado o validación humana independiente.
- Reproducibilidad limitada: una misma semilla puede dar resultados distintos entre runtimes; se recomienda fijar `--revision` con un commit concreto.
- Ejecución de código remoto: el adaptador requiere `trust_remote_code=True`; el autor recomienda revisar el código descargado antes de ejecutarlo.
- Rendimiento de inferencia restringido: una sola secuencia sin padding en CPU en FP32; no apto para cargas concurrentes sin trabajo adicional.
- Licencia MIT: permite uso comercial, pero no se documentan garantías de calidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swarneil19/Eigenseed-Story-30M
- Archivos del modelo: https://huggingface.co/Swarneil19/Eigenseed-Story-30M/tree/main
- Commits (revisiones): https://huggingface.co/Swarneil19/Eigenseed-Story-30M/commits/main
- Demo Story Studio: https://huggingface.co/spaces/Swarneil19/Eigenseed-Story-Studio
- Vídeo de demostración (22 s): https://swarneil1905.github.io/eigenseed-public/story-demo.mp4
- Página del proyecto: https://swarneil1905.github.io/eigenseed-public/
- Repositorio GitHub: https://github.com/Swarneil1905/eigenseed-public
- Descarga Story Studio v0.2.0: https://github.com/Swarneil1905/eigenseed-public/releases/download/v0.2.0/Eigenseed-Story-Studio-v0.2.0.zip
- Runtime C++17: https://github.com/Swarneil1905/eigenseed-public/tree/v0.2.0/runtime
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
