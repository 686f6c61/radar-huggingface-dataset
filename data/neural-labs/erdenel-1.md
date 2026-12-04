# Neural-Labs/Erdenel.1

## Resumen

Erdenel.1 es un modelo de lenguaje de escala minima desarrollado por Neural-Labs. Se trata de un GPT a nivel de caracter (character-level) de 4.843.596 parametros, entrenado desde cero durante aproximadamente 10 horas en CPU sobre un millon de conversaciones cortas generadas de forma sintetica. Su proposito no es competir con modelos de gran escala, sino demostrar que un transformer muy pequeno puede aprender habilidades conversacionales acotadas y reproducibles cuando el dominio de entrenamiento esta controlado.

La arquitectura es un transformer denso de 6 capas, 8 cabezas de atencion, ancho de 256 y una ventana de contexto de 256 caracteres. El modelo opera sobre una lista de caracteres definida en `config.json` en lugar de sobre un vocabulario de subpalabras, lo que simplifica el pipeline pero limita drasticamente la generalizacion fuera de los patrones vistos en entrenamiento.

Su relevancia es fundamentalmente didactica y de investigacion: sirve como banco de pruebas para estudiar entrenamiento desde cero, comportamiento de modelos diminutos y evaluacion de habilidades especificas (memoria de nombre a corto plazo, sumas simples, conteo, deletreo, inversion de palabras, capitales, opuestos, datos de animales y chistes). El autor reporta un 99,6 % de acierto sobre 1.500 preguntas de test reservadas, aunque fuera de esas habilidades el modelo produce respuestas incoherentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo GPT, character-level |
| Parametros totales | 4.843.596 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), codigo en `model.py`, configuracion en `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con 8 cabezas de atencion y dimension de modelo de 256, operando a nivel de caracter. Esto significa que la tokenizacion se reduce a indexar cada caracter contra la lista `chars` definida en `config.json`, sin tokenizador BPE ni SentencePiece. La ventana de contexto es de 256 caracteres, suficiente para turnos de conversacion muy cortos pero insuficiente para parrafos o documentos.

El entrenamiento se realizo desde cero durante aproximadamente 10 horas en CPU sobre un millon de conversaciones cortas generadas de forma sintetica, recogidas en el dataset `Neural-Labs/erdenel-dataset`. No se documenta en la informacion disponible el numero de tokens procesados, la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado adicional. Tampoco se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal o mezclas de expertos; se trata de un transformer convencional de escala muy reducida.

## Capacidades

- Generacion de texto conversacional en ingles dentro de dominios acotados.
- Memoria de nombre a corto plazo durante unos pocos mensajes de la conversacion.
- Aritmetica simple: sumas basicas.
- Conteo y deletreo de palabras.
- Inversion de palabras (escritura al reves).
- Conocimiento de capitales de paises.
- Relacion de opuestos (antonimos).
- Datos basicos sobre animales.
- Generacion de chistes dentro de patrones aprendidos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (entrenado en ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Docencia y divulgacion sobre transformers: el modelo, con menos de 5 millones de parametros y codigo propio en `model.py`, permite explicar de forma tangible tokenizacion a nivel de caracter, atencion y generacion autoregresiva en una sola sesion practica.
- Experimentos de investigacion sobre entrenamiento desde cero: sirve como linea base reproducible para estudiar como varian las habilidades emergentes al escalar datos o parametros en regimenes muy pequenos.
- Pruebas de pipelines de inferencia en CPU: al ejecutarse sin GPU y con pesos de ~0,1 GB, es util para validar integraciones de carga de safetensors, generacion con temperatura 0 y decodificacion por caracter antes de pasar a modelos mayores.
- Evaluacion controlada de habilidades: las 1.500 preguntas reservadas permiten construir suites de test para medir retencion de conocimiento factico acotado (capitales, opuestos, datos de animales) en modelos diminutos.
- Demostraciones interactivas de bajo coste: el Space asociado permite mostrar un chatbot funcional con recursos minimos en charlas, talleres o materiales docentes.
- Pruebas de robustez y alucinacion: al fallar de forma predecible fuera de su dominio, es util para ilustrar el fenomeno de alucinacion y los limites de la generalizacion en modelos pequenos.
- Generacion de respuestas cortas en prototipos offline: para entornos sin GPU ni conexion, puede servir como placeholder en el diseno de interfaces conversacionales antes de integrar un modelo de produccion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Test interno de 1.500 preguntas reservadas | 99,6 % de acierto | Reportado por el autor en la model card; cubre las habilidades del dominio de entrenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El dato del 99,6 % corresponde a un conjunto de evaluacion interno y acotado a las habilidades ensenadas, por lo que no es comparable con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan aproximadamente 0,1 GB en el repositorio.
- GPU recomendadas: no requiere GPU; el autor lo entreno y lo ejecuta en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: inferencia directa con PyTorch y `safetensors` segun el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF no es compatible de forma nativa con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible de forma numerica; por el tamano del modelo y la generacion por caracter, la latencia por token es muy baja en CPU, aunque la decodificacion caracter a caracter limita el throughput en terminos de palabras por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Erdenel.1 (Neural-Labs) | 4,84 M | 256 caracteres | GPT character-level, dominio acotado | MIT | Hugging Face + Space |
| Modelos GPT-2 small | 124 M | 1.024 tokens | GPT BPE, lenguaje general | MIT | Hugging Face |
| Modelos tipo nanoGPT (Karpathy) | ~10 M | variable | GPT character-level didactico | MIT | Repositorio GitHub |
| Modelos tipo TinyStories | ~1-30 M | variable | GPT para narrativa infantil | variable | Hugging Face |

La comparativa es orientativa: Erdenel.1 se situa por debajo de GPT-2 small en parametros y contexto, y su enfoque character-level lo alinea con proyectos didacticos como nanoGPT o TinyStories, si bien estos ultimos no estan disenados especificamente para conversacion con habilidades acotadas. No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Fuera de las habilidades ensenadas (capitales, sumas, conteo, deletreo, inversion, opuestos, animales, chistes) el modelo produce respuestas incoherentes, segun reconoce el propio autor.
- Ventana de contexto de solo 256 caracteres: no admite conversaciones largas, documentos ni instrucciones extensas.
- Entrenado exclusivamente en ingles; no hay soporte multilingue documentado.
- Entrenado sobre conversaciones generadas de forma sintetica: puede reproducir sesgos o patrones artificiales del dataset `Neural-Labs/erdenel-dataset`, cuya composicion no se detalla.
- Riesgo alto de alucinacion fuera del dominio de entrenamiento; no debe usarse para tareas de conocimiento general.
- El 99,6 % de acierto corresponde a un test interno acotado y no es extrapolable a evaluaciones generales.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no es adecuado para produccion en tareas reales de negocio por sus limitaciones de capacidad y contexto.
- No dispone de pesos GGUF ni integraciones con runtimes de inferencia optimizados (vLLM, TGI, llama.cpp), lo que limita su despliegue estandarizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/Erdenel.1
- Space de demostracion: https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Dataset de entrenamiento: https://huggingface.co/datasets/Neural-Labs/erdenel-dataset
