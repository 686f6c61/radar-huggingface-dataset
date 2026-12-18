# shapatov/LLMate

## Resumen

LLMate es un motor de ajedrez desarrollado por el usuario shapatov que combina un transformer encoder-only con una busqueda alpha-beta fail-soft. El modelo recibe la posicion del tablero como una secuencia de 69 tokens (64 casillas, 4 derechos de enroque y 1 columna de paso al paso) y produce dos salidas: una politica con logits para cada una de las 4096 jugadas posibles y una cabeza de valor que estima la probabilidad de victoria, convertida a centipeones para la busqueda.

Con aproximadamente 118 millones de parametros (16 capas, 12 cabezas de atencion, embeddings de 768 dimensiones), LLMate alcanza un rendimiento estimado de 3180 CCRL Blitz, medido en 402 partidas contra distintas versiones de Stash 30-36 en una RTX 4060 Ti simulando el control de tiempo 2'+1" de CCRL. El proyecto es relevante como ejemplo de hibridacion entre redes neuronales y busqueda clasica en ajedrez, un enfoque similar al de Leela Chess Zero pero con una arquitectura transformer y un diseno de tokens especifico para el tablero.

El modelo se distribuye como un state dict en fp32 (formato safetensors, 0.5 GB) bajo licencia GPL-3.0, y el motor es compatible con UCI, por lo que puede integrarse en cualquier interfaz de ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only, 16 capas, 12 cabezas, 768 dimensiones de embedding |
| Parametros totales | Aproximadamente 118M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 69 tokens fijos (64 casillas + 4 enroques + 1 columna de paso) |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (state dict fp32), convertible a .pt para PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only con 16 capas, 12 cabezas de atencion y embeddings de 768 dimensiones, sumando unos 118M de parametros. La entrada consiste en 69 tokens: 64 representan las casillas del tablero, 4 los derechos de enroque y 1 la columna de paso al paso. El tablero se espeja siempre para que el bando que mueve sea el blanco, lo que normaliza la representacion. La cabeza de politica produce un logit por cada una de las 4096 jugadas posibles, enmascarando las ilegales y aplicando softmax sobre las restantes; las subpromociones no estan implementadas. La cabeza de valor produce un unico logit de probabilidad de victoria que se convierte a centipeones para la busqueda.

El entrenamiento se realizo con posiciones de la base de datos de evaluaciones de Lichess, seguido de un ajuste fino para mejorar el juego en finales. La busqueda combina profundizacion iterativa con alpha-beta fail-soft: en nodos donde el modelo confia en una jugada se exploran menos movimientos y las jugadas improbables cuestan mas profundidad; la busqueda de quiescencia se realiza sobre capturas ordenadas por la politica, con stand-pat del valor del modelo; se exploran mas jugadas en la raiz y cuando hay jaque; se usa ordenacion de jugadas por variante principal y una salida temprana cuando tanto la politica como la busqueda confian en una jugada. Incluye una cache simple para las llamadas al modelo, que son costosas.

## Capacidades

- Evaluacion de posiciones de ajedrez mediante una cabeza de valor que estima la probabilidad de victoria.
- Prediccion de jugadas mediante una cabeza de politica con logits para las 4096 jugadas posibles (sin subpromociones).
- Busqueda alpha-beta fail-soft con profundizacion iterativa, quiescencia y ordenacion de jugadas asistida por la politica.
- Cumplimiento del protocolo UCI, lo que permite integrarlo en cualquier interfaz de ajedrez.
- Soporte de opciones UCI: Hash (tamano de cache), Device (cuda o cpu), Clear Hash, Ponder y Model (ruta a los pesos).
- Capacidad de pensar en el tiempo del oponente (Ponder).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso fuera del ambito del ajedrez.

## Casos de uso

- Motor de ajedrez en interfaces graficas: LLMate es compatible con UCI y puede anadirse como motor en cualquier GUI de ajedrez (Arena, CuteChess, lichess local, etc.) configurando el ejecutable `llmate` en Linux/macOS o `llmate.bat` en Windows, con la opcion `Model` apuntando a los pesos.
- Analisis de partidas: la cabeza de valor y la busqueda permiten evaluar posiciones y generar lineas principales, util para revision de partidas o entrenamiento.
- Investigacion en hibridacion red neuronal y busqueda: el codigo abierto (GPL-3.0) y la arquitectura documentada permiten estudiar como un transformer encoder-only se integra con alpha-beta y comparar con enfoques como Leela Chess Zero.
- Competiciones de motores: con una estimacion de 3180 CCRL Blitz, el motor es adecuado para torneos de motores de nivel alto, aunque requiere GPU NVIDIA con CUDA para un rendimiento usable.
- Experimentacion con representaciones de tablero: el diseno de 69 tokens (casillas, enroques, paso al paso) y el espejado del tablero sirven como base para probar variantes de tokenizacion o arquitecturas.
- Ajuste fino en finales: el autor menciona un ajuste fino especifico para finales, lo que hace al motor interesante para estudiar el rendimiento en fases finales y comparar con motores clasicos.
- Despliegue en entornos con GPU consumer: al caber en una RTX 4060 Ti con 0.5 GB de pesos en fp32, es viable en equipos de gama media con CUDA.

## Benchmarks y rendimiento

El autor publica una tabla de rendimiento contra versiones de Stash con ratings CCRL Blitz conocidos, jugadas en una RTX 4060 Ti + Ryzen 5 7600X:

| Oponente | Partidas | Puntuacion | Rendimiento |
|---|---|---|---|
| Stash 30 | 102 | 52 | 3160 |
| Stash 32 | 100 | 37.5 | 3152 |
| Stash 34 | 100 | 32.5 | 3189 |
| Stash 36 | 100 | 31 | 3236 |
| Total | 402 | - | 3182 |

El rendimiento estimado es de 3180 CCRL Blitz. Las condiciones de la medicion: Stash jugo con 63+0.53 s (el control 2'+1" de CCRL escalado a la 7600X, 1.9x mas rapida que la CPU de referencia de CCRL) y LLMate con 198+1.65 s (2'+1" multiplicado por 1.65, ya que una RTX 5090 + Ryzen 9 9950X busca 1.65x mas nodos por segundo que la maquina con 4060 Ti). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 0.5 GB; con cache de evaluacion (opcion Hash, por defecto 1024 MB) el consumo total ronda 1.5-2 GB, aunque el autor no proporciona una cifra exacta.
- GPU recomendadas: el autor uso una RTX 4060 Ti; para un rendimiento optimo se recomienda una GPU NVIDIA con CUDA. La comparacion con una RTX 5090 + Ryzen 9 9950X indica que esa configuracion busca 1.65x mas nodos por segundo que la 4060 Ti.
- Cabe en GPU consumer: si, en una RTX 4060 Ti y previsiblemente en cualquier GPU NVIDIA con al menos 2-3 GB de VRAM.
- Opciones de despliegue: el motor se ejecuta como proceso UCI con Python 3.12 o superior, PyTorch, chess, numpy y safetensors; soporta `cuda` o `cpu` mediante la opcion UCI `Device`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un motor de ajedrez).
- Latencia y throughput: no se proporcionan cifras absolutas de nodos por segundo; solo la comparacion relativa de 1.65x entre la 4060 Ti y la 5090. La primera llamada `isready` tarda unos segundos mientras se carga y compila el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLMate | ~118M | 69 tokens (posicion fija) | ~3180 CCRL Blitz (estimado) | GPL-3.0 | Hugging Face y GitHub |
| Leela Chess Zero | No disponible en la informacion | No disponible | No disponible | GPL-3.0 (conocido del proyecto) | No disponible en la informacion |
| Stash | No disponible | No disponible | Ratings CCRL Blitz conocidos (usados como ancla) | No disponible | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa detallada con alternativas; los unicos datos concretos son los ratings de Stash usados como referencia en la medicion del autor.

## Limitaciones y advertencias

- Las subpromociones no estan implementadas en la cabeza de politica, lo que puede limitar la calidad en posiciones que las requieran.
- El rendimiento de 3180 CCRL Blitz es una estimacion basada en 402 partidas contra versiones de Stash, no un rating oficial de CCRL.
- Requiere Python 3.12 o superior y, para una velocidad usable, una GPU NVIDIA con CUDA; en CPU el rendimiento sera previsiblemente mucho menor.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribucion derivada debe mantenerse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- La cache de evaluacion (opcion Hash) consume memoria adicional (1024 MB por defecto) y las llamadas al modelo son costosas, segun el propio autor.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No se han publicado datos sobre sesgos, alucinacion (no aplica en el sentido habitual) ni comportamiento en idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son limitados.
- El archivo safetensors debe convertirse a .pt para usarse con el motor, segun las instrucciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/shapatov/LLMate
- Repositorio GitHub: https://github.com/shapatov/llmate
- Archivo model.py: https://github.com/shapatov/llmate/blob/main/model.py
- Releases (pesos llmate.pt): https://github.com/shapatov/llmate/releases
- Base de datos de evaluaciones de Lichess: https://database.lichess.org/#evals
