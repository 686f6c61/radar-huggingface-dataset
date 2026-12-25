# wangmingye0119/Qwen3-4B-IFStruct

## Resumen

Qwen3-4B-IFStruct es un ajuste fino de Qwen/Qwen3-4B orientado a un unico objetivo: seguir instrucciones de salida estructurada en JSON y YAML con precision estricta sobre nombres de campo, tipos, rangos numericos, valores permitidos, longitudes de lista, objetos envolventes y bloques de codigo. Lo publica el usuario wangmingye0119 bajo licencia Apache 2.0 y esta disponible en formato safetensors (pesos completos fusionados tras QLoRA) y GGUF (incluida una cuantizacion Q8_0 usada para la evaluacion).

El modelo parte de la arquitectura Qwen3-4B de 4.000 millones de parametros y fue entrenado integramente en un portatil con una RTX 5060 de 8 GB mediante QLoRA en rango 32, con rondas de datos sinteticos seguidas de optimizacion por preferencias (DPO) y una extrapolacion final de pesos sin entrenamiento adicional. La ultima ronda reporta 91,40 sobre 100 en IFStruct v1.0 (2.000 prompts, 1.828 respuestas validas), frente a los 83,15 de la primera ronda.

Su relevancia es acotada pero concreta: para pipelines que exigen conformidad estricta con un esquema de salida, este modelo ofrece una alternativa especializada sobre Qwen3-4B a la REVISION CONSTRAINED DECODING, aunque a costa de no medir capacidades generales y de posibles regresiones fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B; alcance del recuento sin verificar segun la ficha de Hugging Face) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 confirmado en el repo); configuracion nf4 usada durante el entrenamiento QLoRA |
| Idiomas soportados | Ingles (tag de la ficha: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el tamano de Qwen/Qwen3-4B y anade un ajuste QLoRA (cuantizacion nf4, rango 32) fusionado en los pesos completos. El entrenamiento es exclusivamente supervisado y por preferencias sobre tareas sinteticas generadas con un generador propio de temas, listas de campos y listas de opciones: los contenidos se produjeron con Qwen3-4B en decodificacion restringida, se renderizaron por codigo y solo se conservaron las muestras que el validador de IFStruct acepto.

El proceso consta de seis rondas documentadas: ronda 1 con 2.047 ejemplos y 2 epocas; ronda 2 con 1.928 ejemplos y 1 epoca incluyendo fallos de la ronda 1; ronda 3 con DPO sobre unos 150 pares (respuesta correcta frente a respuesta erronea propia); ronda 4 con 3.304 ejemplos y 1 epoca seguida de DPO sobre 265 pares; ronda 5 con DPO sobre 219 pares nuevos; y ronda 6 sin entrenamiento, mediante extrapolacion de pesos (ronda 5 + 1,0 x (ronda 5 - modelo de ronda 4 antes de su DPO)), con el factor 0,5 o 1,0 seleccionado sobre tareas propias y verificado en un conjunto fresco de 600. Destaca como innovacion tecnica propia la extrapolacion de tareas (task arithmetic) como sustituto de un entrenamiento adicional.

## Capacidades

- Generacion de texto con ad hoc a formatos: salida conforme a esquemas JSON y YAML con nombres de campo, tipos, rangos numericos, valores permitidos y longitudes de lista exactos.
- Control de elementos estructurales: objetos envolventes y bloques de codigo (code fences) segun lo pida la instruccion.
- Generacion condicionada por esquema en tareas sinteticas con listas de opciones extensas y rangos numericos amplios.
- Modo de pensamiento desaconsejado: la tarjeta indica usar `enable_thinking=False`.
- Capacidad multilingue: limitada al ingles segun los tags de la ficha.
- No hay datos sobre tool calling, function calling ni comportamiento de agente en la informacion disponible.

## Casos de uso

- Validacion de extraccion de datos en pipelines de ingesta: el modelo devuelve JSON con tipos y rangos respetados, lo que permite validar contra esquema sin decodificacion restringida adicional y reducir reintentos en ETL.
- Generacion de configuraciones YAML para herramientas internas: al respetar objetos envolventes y valores permitidos, la salida puede cargarse directamente en CI sin capas de reparacion.
- Formularios estructurados en aplicaciones de backoffice: conversiones de texto libre a JSON con longitudes de lista y valores enumerados fijos, utiles para integrar con APIs existentes.
- Relleno de plantillas de informes tecnicos: los campos de texto largo permiten anotaciones narrativas dentro de un esquema fijo, aunque con la caveat de repeticiones en textos muy largos.
- Evaluacion y benchmarking de conformidad estructural: sirve como referencia especializada para comparar tasas de conformidad frente a decodificacion restringida o modelos generalistas.
- Pruebas de pipelines de CI/CD en local: disponible en GGUF (incluido Q8_0), puede ejecutarse con llama.cpp en una GPU consumer de 8 GB para tests de integracion de formatos antes de desplegar.
- Extraccion en entorno de baja latencia con llama.cpp servido en paralelo: la evaluacion oficial se ejecuto con 8 peticiones paralelas sobre Q8_0, lo que documenta un perfil de despliegue ligero.

## Benchmarks y rendimiento

| Modelo / ronda | IFStruct v1.0 (2.000 prompts) |
|---|---|
| Ronda 1 | 83,15 |
| Ronda 3 | 87,30 |
| Ronda 4 | 88,75 |
| Ronda 5 | 89,50 |
| Ronda 6 (Qwen3-4B-IFStruct) | 91,40 (1.828 de 2.000) |

Condiciones de la evaluacion: ejecucion unica con el evaluador oficial sobre el conjunto de test completo, temperatura 0, max_tokens 16.000, sin decodificacion restringida, pensamiento desactivado, archivo GGUF Q8_0 servido con llama.cpp a 8 peticiones paralelas y sin reintentos. Las peticiones que superan el limite de 120 s del evaluador cuentan como fallo (19 de 2.000 sin respuesta), por lo que un hardware mas lento puede puntuar menos. Error de muestreo estimado en +-1,2 puntos; el salto de la ronda 4 a la 5 podria deberse al azar. Los pesos safetensors no se puntuaron por separado y Qwen3-4B sin modificar no se ejecuto en esta evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5 GB para el GGUF Q8_0 de un modelo de 4B (según las convenciones habituales de cuantizacion); no hay peticiones de memoria medidas en la tarjeta.
- Hardware de entrada documentado: el ajuste se realizo en una RTX 5060 de 8 GB mediante QLoRA con cuantizacion nf4.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 5060, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); A100/H100 no son necesarias pero sirven para mayor concurrencia.
- Despliegue: llama.cpp (configuracion oficial documentada en formato GGUF Q8_0 con 8 peticiones paralelas); no hay informacion sobre soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la evaluacion impone 120 s por peticion y 19 de 2.000 superaron ese limite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFStruct v1.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wangmingye0119/Qwen3-4B-IFStruct | 4B | no disponible | 91,40 (1.828/2.000) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la ficha | No ejecutado en la evaluacion oficial | Apache 2.0 | Hugging Face |
| Alternativas especializadas en salida estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

La tarjeta no publica comparativas con otros modelos; la unica referencia emperica es la propia progresion por rondas. Qwen3-4B sin modificar no se evaluo oficialmente en este conjunto.

## Limitaciones y advertencias

- Ajuste fino orientado a una habilidad acotada: las capacidades generales no se midieron y pueden ser peores que las del modelo base.
- Los campos de texto muy largos pueden terminar en repeticiones.
- Puntuacion no completamente ciega: el formato del test se estudio de antemano (estadisticas globales y seis prompts de ejemplo) y, tras la ronda 1, se usaron recuentos de tipos de error del test para ampliar las tareas de entrenamiento (listas de opciones mas largas, textos mas largos, rangos numericos mas dificiles). El test oficial se ejecuto cinco veces (rondas 1, 3, 4, 5 y 6); la unica lista de opciones compartida con el test es easy/medium/hard.
- Error de muestreo de aproximadamente +-1,2 puntos; el paso de la ronda 4 a la 5 podria ser casualidad.
- Condiciones de reproduccion sensibles al hardware: peticiones que superen los 120 s cuentan como fallo, por lo que equipos mas lentos pueden obtener puntuaciones inferiores.
- Requisitos de uso explicitos: pensamiento desactivado (`enable_thinking=False`) y temperatura 0.
- Idiomas: solo ingles segun los tags; comportamiento en castellano no medido.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estandar (atribucion, inclusion del aviso de licencia), sin restricciones adicionales conocidas.
- Nota de transparencia del autor: la mayor parte del codigo y los experimentos fueron asistidos por un asistente de IA (Claude); conviene tenerlo presente para reproducibilidad y trazabilidad.
- El resumen de parametros de la ficha de Hugging Face esta sin verificar; no se deben inferir tamanos de pesos o VRAM de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangmingye0119/Qwen3-4B-IFStruct
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
