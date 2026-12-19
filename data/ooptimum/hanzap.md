# ooptimum/hanzap

## Resumen

Hanzap es un conjunto de modelos de traduccion automatica neuronal desarrollados por ooptimum para la aplicacion movil Hanzap, orientada a la traduccion en dispositivo (on-device) entre chino y ruso/ingles. El repositorio en Hugging Face distribuye los ficheros de pesos que consume la aplicacion, con variantes para Android y iPhone, divididas en version base y version mejorada.

El modelo esta empaquetado en formato MLX (libreria mlx), lo que indica que los pesos estan preparados para ejecucion optimizada en hardware Apple Silicon, aunque el repositorio incluye tambien ficheros binarios para Android (`lm0.bin`, `lm.bin`). El tamano total del repositorio es de 1,3 GB, coherente con un modelo de traduccion compacto pensado para inferencia local en movil.

Su relevancia es limitada fuera de su ecosistema: la licencia Hanzap Model License 1.0 restringe el uso a la propia aplicacion Hanzap, por lo que no es un modelo abierto para integracion general en proyectos de terceros. No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (formato MLX y binarios; arquitectura interna no declarada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino, ruso, ingles (segun la model card: traduccion chino → ruso e ingles) |
| Licencia | Hanzap Model License 1.0 (licencia propia, uso restringido a la app Hanzap) |
| Formato de pesos | MLX (repositorio etiquetado como `mlx`), safetensors y ficheros binarios `.bin` para Android (`lm0.bin`, `lm.bin`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura del modelo (tipo de transformer, numero de capas, dimensiones ocultas, mecanismo de atencion, etc.). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO.

Lo unico que se indica es la organizacion de los artefactos: dos variantes por plataforma (base y mejorada) para Android (`android/lm0.bin` y `android/lm.bin`) y para iPhone (`lm0/` y `lm/`), con hashes SHA-256 listados en `models-files.txt`. Los componentes upstream mantienen sus propias licencias, incluida Apache 2.0 (`LICENSE-Apache-2.0.txt`), lo que sugiere que el modelo puede apoyarse en componentes de terceros bajo esa licencia, aunque no se especifica cuales.

## Capacidades

- Traduccion automatica chino → ruso e ingles, segun la descripcion de la model card.
- Ejecucion en dispositivo (on-device) en Android e iPhone, disenada para integrarse en la aplicacion Hanzap.
- Variantes base y mejorada por plataforma, lo que permite a la app elegir entre un modelo mas ligero y otro de mayor calidad.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en dispositivo dentro de la app Hanzap: el modelo se descarga desde la propia aplicacion y se ejecuta localmente en Android e iPhone para traducir texto chino a ruso o ingles sin conexion a servidores externos.
- Traduccion offline en movilidad: al residir los pesos en el dispositivo, permite traducir en entornos sin conectividad, escenario habitual en viajes o zonas con cobertura limitada.
- Traduccion de conversaciones y mensajes en la app: la variante mejorada (`lm.bin` / `lm/`) estaria pensada para casos donde prima la calidad frente al consumo de recursos.
- Traduccion con restricciones de recursos: la variante base (`lm0.bin` / `lm0/`) permite ofrecer traduccion en dispositivos con menos memoria o almacenamiento.
- Integracion como componente de traduccion en flujos de la app Hanzap: los ficheros y sus SHA-256 en `models-files.txt` permiten verificar integridad tras la descarga.
- Evaluacion de modelos de traduccion compactos para movil: el repositorio sirve como referencia de empaquetado de pesos para inferencia local en Android y Apple Silicon, aunque su licencia impide reutilizarlo fuera de Hanzap.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el tamano del repositorio es de 1,3 GB, lo que da una cota superior aproximada del espacio de almacenamiento necesario para los pesos.
- GPU recomendadas: no disponible. El uso de la libreria MLX sugiere ejecucion en Apple Silicon (iPhone y Mac con chip de la serie M), pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; el enfoque declarado es movil (Android e iPhone), no estaciones de trabajo.
- Opciones de despliegue: la model card indica que los ficheros los descarga y utiliza la propia aplicacion Hanzap. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas. A modo orientativo, se citan modelos de traduccion compactos de proposito general, aunque la comparacion cuantitativa no es posible con la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hanzap (ooptimum) | no disponible | no disponible | Hanzap Model License 1.0 (uso restringido a la app Hanzap) | Hugging Face, formato MLX y binarios |
| Helsinki-NLP/opus-mt (familia) | ~70-300 M (segun variante) | no disponible | Apache 2.0 / CC-BY (variable) | Hugging Face |
| NLLB-200 (Meta) | 600 M a 54 B (segun variante) | no disponible | CC-BY-NC 4.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia restrictiva: la Hanzap Model License 1.0 limita el uso a la aplicacion Hanzap. Cualquier uso comercial o integracion en terceros requiere contactar con support@hanzap.com.
- La version en ruso de la licencia prevalece sobre la inglesa, lo que introduce un riesgo juridico adicional si no se revisa el texto en ruso.
- Idiomas limitados: solo se declara traduccion chino → ruso e ingles; no hay soporte documentado para otros pares.
- Ausencia total de documentacion tecnica: no hay datos de arquitectura, parametros, contexto ni entrenamiento, lo que impide evaluar sesgos, riesgo de alucinacion o calidad de forma independiente.
- Sin benchmarks publicados: no es posible verificar el rendimiento frente a alternativas.
- Dependencia del ecosistema Hanzap: los ficheros estan pensados para ser consumidos por la app, no como libreria generica; la integracion en otros pipelines no esta soportada ni documentada.
- Componentes upstream bajo licencias propias (Apache 2.0): deben respetarse las obligaciones de atribucion correspondientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ooptimum/hanzap
- Licencia (ingles): https://huggingface.co/ooptimum/hanzap/blob/main/MODEL-LICENSE-Hanzap-en.md
- Licencia (ruso, prevalece): https://huggingface.co/ooptimum/hanzap/blob/main/MODEL-LICENSE-Hanzap-ru.md
- Contacto para licencias adicionales: support@hanzap.com
