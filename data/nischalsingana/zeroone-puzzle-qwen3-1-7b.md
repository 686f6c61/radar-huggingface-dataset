# NischalSingana/zeroone-puzzle-qwen3-1.7b

## Resumen

zeroone-puzzle-qwen3-1.7b es un adaptador LoRA de rango 32 desarrollado por NischalSingana (equipo Team ZeroOne) sobre el modelo base Qwen/Qwen3-1.7B, presentado como envio para la competicion Innov-AI-tion 2027 en la categoria "Small Brain, Big Reasoning". El objetivo declarado es resolver problemas de logica y aptitud numerica mediante razonamiento generado paso a paso, un nicho donde los modelos pequenos suelen degradarse al aumentar la longitud de la cadena de razonamiento.

El adaptador anade 34,8 millones de parametros entrenables sobre los 1.720 millones del modelo base, para un total de 1.755 millones de parametros en inferencia. Se entreno con 3,3 millones de tokens de soluciones de rompecabezas generadas por programa, lo que constituye un conjunto de datos sintetico muy acotado y orientado a la verificacion de respuestas.

Su relevancia practica es limitada fuera del ambito de la competicion: no hay datos de benchmarks, ni de idiomas soportados, ni de evaluacion independiente. Resulta interesante como ejemplo de especializacion de bajo coste mediante LoRA sobre un modelo de 1,7 B con licencia Apache-2.0, pero el repositorio no documenta el rendimiento del adaptador ni su comportamiento fuera del dominio de puzzles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA de rango 32 |
| Parametros totales | 1.755.440.128 (1.720.574.976 base + 34.865.152 LoRA) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 4,1 GB; adaptador en `adapter/`) |

Notas adicionales verificables: el repositorio contiene los ficheros sin modificar de Qwen/Qwen3-1.7B en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, junto con el adaptador en la carpeta `adapter/`. El fichero `weights_sha256.txt` incluye el SHA-256 de cada archivo de pesos. No se especifica el metodo de cuantizacion ni la longitud de contexto soportada por el adaptador.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de 1,7 mil millones de parametros, un transformer decoder-only denso con atencion causal, sobre el que se aplica un adaptador LoRA de rango 32 con 34.865.152 parametros entrenables. El adaptador se entrena sobre los pesos congelados del modelo base; el repositorio distribuye ambos conjuntos de pesos por separado.

El entrenamiento del LoRA utilizo 3,3 millones de tokens de soluciones de rompecabezas escritas por programa ("program-written puzzle solutions"), es decir, un corpus sintetico generado automaticamente y no datos humanos ni conjuntos generales. No se documentan trucos tecnicos adicionales como decodificacion especulativa, atencion lineal o tecnicas de RLHF/DPO; tampoco se detalla la composicion del dataset mas alla de la mencionada procedencia programatica.

## Capacidades

- Generacion de texto en modo conversacional, segun el pipeline `text-generation`.
- Razonamiento paso a paso orientado a problemas de logica y aptitud ("aptitude puzzles"), segun la model card.
- Produccion de soluciones de puzzles en formato verificable, entrenadas sobre soluciones generadas por programa.
- Compatibilidad con transformers y con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Uso con el adaptador activado o desactivado, segun la utilidad `solve.py` del repositorio de codigo del autor.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling y soporte de agentes: no disponible (no se documenta).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de razonamiento en competiciones de logica: el modelo esta pensado para el circuito Innov-AI-tion 2027, donde se compara la precision en puzzles de logica con modelos pequenos; el adaptador permite evaluar soluciones generadas paso a paso frente a soluciones programaticas de referencia.
- Generacion de explicaciones didacticas para problemas de aptitud: el LoRA se entreno con soluciones verificadas, por lo que puede producir cadenas de razonamiento en problemas de series numericas o deduccion logica, siempre que se valide la salida.
- Base para investigacion en LoRA de bajo coste: con 34,8 M de parametros entrenables sobre un modelo de 1,7 B y Apache-2.0, sirve como plantilla reproducible para estudiar el efecto de adaptadores de rango 32 en tareas de razonamiento acotadas.
- Prototipos de tutorizacion de logica en entornos academicos: el modelo, con 1,7 B y cuantificable a 4 bits en una GPU de consumo, puede desplegarse en equipos modestos para asistir en ejercicios de aptitud, siempre con revision humana.
- Comparativa de baseline frente al modelo base: el script `solve.py` del autor permite alternar el adaptador y comparar el comportamiento del modelo base Qwen3-1.7B frente al adaptador en el mismo conjunto de entradas, estableciendo un baseline de investigacion.
- Analisis de deriva fuera de dominio: util para estudiar cuanto se especializa un LoRA de rango 32 en un corpus sintetico de 3,3 M de tokens, comparando rendimiento en puzzles frente a tareas generales de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision en puzzles, MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia no verificada por el autor, un modelo de 1,755 mil millones de parametros en FP16 ronda los 3,5 GB, y en cuantizacion de 4 bits aproximadamente 0,9-1,1 GB, pero el repositorio no publica cuantizaciones GGUF ni mediciones.
- GPU recomendadas: no especificadas en la model card. El modelo base Qwen3-1.7B puede ejecutarse en GPU de consumo con cuantizacion, pero no se documenta en este repositorio.
- GPU de consumo: cabe razonablemente en tarjetas con 8 GB o mas en 16 bits (dato derivado del tamano, no verificado), aunque no se publica medicion.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference y endpoints compatibles (por tags del repositorio). No se indica soporte de vLLM, llama.cpp ni Ollama, ni se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio pesa 4,1 GB porque incluye pesos base sin modificar y el adaptador; el adaptador solo son 34,8 M de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NischalSingana/zeroone-puzzle-qwen3-1.7b | 1,755 M (LoRA r32 sobre Qwen3-1.7B) | No disponible | Sin benchmarks publicados | Apache-2.0 | Repo HF (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B | 1,720 M | No disponible en este repositorio; heredado del modelo base | No disponible en esta informacion | Apache-2.0 | Repo HF oficial |
| Adaptadores LoRA de rango 32 de proposito general | Variable | Variable | No disponible | Depende del modelo base | No disponible |

No se han encontrado otros modelos especializados comparables en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No hay datos de benchmarks del adaptador, ni comparaciones con el modelo base o con modelos de tamano similar; se desconoce su rendimiento real fuera del dominio de entrenamiento.
- El entrenamiento se realizo sobre 3,3 millones de tokens de soluciones generadas por programa, un corpus pequeno y sintetico, con riesgo de sobreajuste al formato de los puzzles del autor.
- No se documentan los idiomas soportados; probablemente el comportamiento se degrade fuera del ingles o dentro del idioma del dataset de entrenamiento, pero no esta confirmado.
- No se indican la longitud de contexto del adaptador ni su compatibilidad con contextos extendidos de Qwen3.
- Riesgo de alucinacion en tareas generales fuera de puzzles no evaluado; no se ha medido con tecnicas de evaluacion de robustez.
- No se documentan sesgos; al basarse en datos sinteticos generados por programa, el alcance de los sesgos queda indeterminado.
- La licencia Apache-2.0 permite uso comercial y redistribucion con atribucion, sujeta al cumplimiento de las condiciones de la propia licencia; no se distinguen condiciones adicionales en la model card.
- El repositorio es un envio de competicion (Innov-AI-tion 2027) sin mantenimiento anunciado, con 0 descargas y 0 likes; su soporte futuro es incierto.
- La model card advierte explicitamente de que el recuento de parametros esta sin verificar ("Alcance del recuento de parametros sin verificar") en los metadatos de Hugging Face; los datos de parametros citados provienen de la propia model card del autor.
- Se requiere usar el script `solve.py` del repositorio de codigo para reproducir el modo de muestreo previsto (adaptador activado o desactivado); no se describe en detalle su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NischalSingana/zeroone-puzzle-qwen3-1.7b
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`)
- Fichero de verificacion de pesos: `weights_sha256.txt` en el repositorio (ruta relativa)
- Carpeta del adaptador: `adapter/` en el repositorio (ruta relativa)
- Script de inferencia `solve.py`: citado en la model card; el enlace al repositorio de codigo no se proporciona en la informacion disponible
- Papers, blogs, demos y herramientas adicionales: no disponibles en la informacion proporcionada
