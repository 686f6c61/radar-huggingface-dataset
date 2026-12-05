# Sergey321-345/XENON-MICRO-FRICTION

## Resumen

XENON MICRO-FRICTION v0.8 es una red neuronal experimental desarrollada por XenLogic (autor de Hugging Face: Sergey321-345) para el analisis de secuencias de eventos de interaccion en navegador, la deteccion de friccion de interaccion y la generacion de informes diagnosticos. Se trata de un modelo de clasificacion de texto de muy pequeno tamano (3.000.175 parametros) construido sobre una arquitectura GRU personalizada en PyTorch, no sobre un transformer.

El modelo resuelve un problema acotado: dado un flujo de eventos de interaccion web, clasifica el estado en tres categorias (NORMAL, CONFUSION, BLOCKED) y puede redactar descripciones diagnosticas en ingles e informes en ruso. Su relevancia es limitada y experimental: se entreno sobre 5.000.000 de registros sinteticos y sus metricas de validacion (100,00% de precision en clasificacion de estado, 96,40% de precision de token en modo teacher forcing) proceden exclusivamente de datos sinteticos, sin validacion sobre sitios web reales.

La model card advierte explicitamente de que se trata de un modelo de investigacion que requiere calibracion antes de cualquier despliegue en produccion. En una prueba exploratoria con 15 sitios web, el modelo predijo NORMAL para los 15, mientras que la instrumentacion del navegador detecto un error de JavaScript en uno de ellos, lo que evidencia una capacidad de deteccion aun no demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU personalizada en PyTorch (no transformer) |
| Parametros totales | 3.000.175 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, ruso |
| Licencia | other (license_name: unspecified) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura GRU (gated recurrent unit) personalizada implementada en PyTorch, segun declara el autor en la model card. No se trata de un transformer ni de un modelo de mezcla de expertos, y no se especifican el numero de capas, la dimension oculta ni la longitud maxima de secuencia que admite la red. La inferencia requiere el codigo de arquitectura personalizado del autor, ya que no se trata de una arquitectura estandar reconocible por librerias genericas.

El entrenamiento se realizo sobre 5.000.000 de registros sinteticos de secuencias de eventos de interaccion. No se documentan el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. La model card no describe innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal; el interes del modelo reside en su dominio de aplicacion (analisis de friccion UX) mas que en su arquitectura.

## Capacidades

- Clasificacion de estados de interaccion en tres clases: NORMAL (interaccion esperada o exitosa), CONFUSION (posible dificultad de interaccion) y BLOCKED (interaccion aparentemente bloqueada).
- Generacion de descripciones diagnosticas en ingles a partir de secuencias de eventos.
- Generacion de informes diagnosticos en ruso.
- Procesamiento de secuencias de eventos de navegador (no de texto libre generico).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ingles y ruso.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Monitorizacion de friccion UX en entornos controlados: el modelo puede clasificar secuencias de eventos capturadas por instrumentacion de navegador para senalar interacciones con posible confusion, siempre que se calibre previamente con datos reales del sitio.
- Generacion de informes de diagnostico automatizados: a partir de una secuencia de eventos, produce una descripcion en ingles o un informe en ruso que un analista puede revisar como borrador inicial.
- Prototipado de pipelines de analitica web: sirve como componente de prueba en un sistema de telemetria de interaccion antes de sustituirlo por un modelo validado.
- Investigacion academica sobre deteccion de friccion: su tamano reducido (3 millones de parametros) facilita experimentos reproducibles y comparaciones con otras aproximaciones.
- Clasificacion por lotes de sesiones historicas: por su bajo coste computacional, puede procesar grandes volumenes de secuencias de eventos en CPU para triaje preliminar.
- Filtro de segunda opinion en QA de interfaces: puede integrarse como senal adicional, nunca como sustituto, en flujos de prueba funcional de sitios web multilingues (ingles y ruso).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Precision de clasificacion de estado | 100,00% | Validacion sobre datos sinteticos |
| Precision de token (teacher forcing) | 96,40% | Validacion sobre datos sinteticos |
| Prediccion NORMAL en prueba real | 15 de 15 sitios | Prueba exploratoria; 1 sitio tenia un error de JavaScript no detectado |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card y no establecen precision sobre sitios web reales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (3 millones de parametros en float32 ocupan aproximadamente 12 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050 o superior) es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: al requerir codigo de arquitectura personalizado, no es compatible de forma directa con vLLM, llama.cpp, Ollama o TGI; el despliegue debe hacerse con PyTorch cargando los pesos safetensors junto con la definicion de la GRU del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XENON MICRO-FRICTION v0.8 | 3.000.175 | no disponible | Clasificacion de friccion UX | other (unspecified) | Hugging Face |
| Modelos de clasificacion de texto tipo DistilBERT | ~66 millones | 512 tokens | Clasificacion de texto general | Apache 2.0 | Hugging Face, ampliamente desplegados |
| Modelos de analisis de comportamiento web (p. ej. clasificadores tabulares) | variable | no aplica | Prediccion de abandono o conversion | variable | variable |

No se dispone de modelos publicos comparables especificamente en la tarea de deteccion de friccion de interaccion en navegador a partir de secuencias de eventos; la comparativa anterior es orientativa por categoria de tarea y tamano.

## Limitaciones y advertencias

- Modelo de investigacion experimental: la propia model card indica que requiere evaluacion y calibracion adicionales antes de produccion.
- Entrenado principalmente sobre secuencias de eventos sinteticas; el rendimiento en sitios web reales no esta demostrado y la prueba exploratoria con 15 sitios sugiere sobreconfianza en la clase NORMAL.
- Puede producir informes incorrectos o contradictorios.
- Puede sobreestimar la confianza de sus clasificaciones.
- No sustituye a las pruebas funcionales completas de navegador.
- Requiere codigo de arquitectura PyTorch personalizado para la inferencia, lo que dificulta su integracion con herramientas estandar.
- Licencia "other" con nombre "unspecified": no se aclaran las condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Idiomas limitados a ingles y ruso; sin soporte documentado de castellano.
- Sesgos conocidos: no documentados, aunque el entrenamiento sintetico puede introducir sesgos de distribucion no representativos del trafico real.
- Riesgo de alucinacion en la generacion de informes diagnosticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sergey321-345/XENON-MICRO-FRICTION
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
