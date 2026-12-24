# Thox-ai/ThoxMesh-32B

## Resumen

ThoxMesh-32B es un derivado de Qwen/Qwen3-32B (arquitectura dense) publicado por Thox-ai que no incorpora entrenamiento propio: la contribucion del autor consiste en el empaquetado con un perfil de sistema propio (THOX Mesh system profile) y un paquete de conocimiento versionado (THOX Knowledge Pack v0.1). El modelo se distribuye como archivo GGUF para Ollama y llama.cpp, con una unica variante Q4_K_M de 20,20 GB.

Su relevancia es limitada pero concreta: sirve como linea base dense de un nodo unico dentro de la familia THOX Mesh, pensada para comparaciones posteriores con la variante MoE (ThoxMesh-30B-A3B) y para despliegues local-first en estacion de trabajo o GPU. Al no haber reentrenamiento, el comportamiento subyacente es el de Qwen3-32B, con las diferencias atribuibles a plantilla, ajustes de configuracion y prompt de sistema.

Las mediciones publicadas (un unico run del 13 de diciembre de 2026 sobre 50 items por conjunto, con Ollama 0.40.22 y modo de razonamiento activado) muestran mejoras marginales en GSM8K (96,0 % frente a 92,0 %) y MATH (66,0 % frente a 64,0 %), un ligero retroceso en ARC-Challenge (96,0 % frente a 98,0 %) y un empate tecnico en llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense (derivado de Qwen/Qwen3-32B) |
| Parametros totales | 32B |
| Parametros activos | no aplica (modelo dense) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada, 20,20 GB); compatible con el resto de cuantizaciones de GGUF generadas a partir del modelo base |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer dense de 32B parametros cuyos pesos proceden integramente de Qwen/Qwen3-32B. Thox-ai declara explicitamente que no ha entrenado los pesos: su aportacion es el empaquetado (Modelfile, manifiesto y knowledge pack) junto con el perfil de sistema THOX Mesh. En consecuencia, no hay datos publicados sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO propias de este derivado.

La innovacion declarada no es algorítmica sino de configuracion: un prompt de sistema con routing policy, un paquete de conocimiento versionado y una evaluacion estandarizada propia (GSM8K, MATH niveles 1 a 4, ARC-Challenge, 146 prompts held-out de function calling y 100 preguntas sin herramienta aplicable). Conviene senalar que la model card incluye un aviso de que las afirmaciones de la tarjeta anterior no fueron re-medidas y que los numeros vigentes corresponden a un unico run con 50 items por conjunto, con margen de error de ±4 puntos a 150 items y ±7 a 50.

## Capacidades

- Generacion de texto y razonamiento de cadena larga mediante el modo de pensamiento de Qwen3 (etiquetas think).
- Resolucion de problemas matematicos: 96,0 % en GSM8K y 66,0 % en MATH niveles 1 a 4 en la evaluacion THOX.
- Razonamiento de sentido comun y ciencia a nivel de bachillerato: 96,0 % en ARC-Challenge.
- Function calling / tool calling nativo: 100 % de llamadas emitidas cuando procede y 100 % de rechazos correctos cuando ninguna herramienta encaja, segun la evaluacion THOX.
- Razonamiento multi-paso encadenado apto para flujos de agente, aunque sin orquestacion propia incluida.
- Capacidad multilingue limitada: la tarjeta declara unicamente ingles; el multilingue de Qwen3-32B no esta documentado ni validado para este empaquetado.
- Sin vision ni audio: es un modelo exclusivamente de texto.
- Grounding sobre el THOX Knowledge Pack v0.1 (8/8 en la prueba de desarrollo) y rechazo de trampas de fabricacion.

## Casos de uso

- Asistencia matematica en estacion de trabajo: el modelo alcanza 96,0 % en GSM8K y 66,0 % en MATH L1-4 con una mediana de 1.182 y 2.022 tokens de respuesta respectivamente; es adecuado para resolucion de ejercicios con explicacion paso a paso en local, sin envio de datos a la nube.
- Automatizacion de integracion con herramientas internas: la tasa del 100 % de emision de llamadas nativas y del 100 % de abstencion cuando ninguna herramienta aplica lo hace utilizable como enrutador de function calling en backends propios, siempre que se validen los argumentos (el exact match es del 66,0 %).
- Despliegue local-first con Ollama: la publicacion oficial en Ollama permite arrancarlo con un solo comando y mantener los datos en la maquina, un requisito habitual en entornos con restricciones de soberania de datos.
- Linea base de evaluacion comparativa: su papel explicito como dense baseline frente a ThoxMesh-30B-A3B lo hace util para experimentos controlados de MeshStack donde se quiera medir el efecto de la arquitectura MoE con el mismo arnes de evaluacion.
- Generacion de codigo asistida en editor: siendo un derivado de Qwen3-32B con contexto no documentado aqui, es aplicable a autocompletado y explicacion de codigo en local; el maximo de 4,87 tok/s medido en host compartido limita su uso interactivo a configuraciones con GPU.
- Sistemas de preguntas y respuestas sobre documentacion corporativa: el Knowledge Pack versionado y la prueba de grounding 8/8 permiten fijar un corpus cerrado con rechazo explicito de preguntas fuera de alcance.
- Bateria de pruebas de regresion en CI: al estar fijada la SHA256 del archivo Q4_K_M (20.201.240.160 bytes), se puede verificar la reproducibilidad del artefacto en pipelines de despliegue.

## Benchmarks y rendimiento

Evaluacion estandar THOX (un run del 13 de diciembre de 2026, 50 items por conjunto, Ollama 0.40.22, modo de pensamiento activado, semilla por item, prompt de sistema plano, NVIDIA L40S en AWS):

| Test | Base (Qwen/Qwen3-32B) | ThoxMesh-32B |
|---|---|---|
| GSM8K accuracy | 92,0 % | 96,0 % |
| MATH L1-4 accuracy | 64,0 % | 66,0 % |
| ARC-Challenge accuracy | 98,0 % | 96,0 % |
| Tool calls: llamada nativa emitida | 100,0 % | 100,0 % |
| Tool calls: exact match | 68,0 % | 66,0 % |
| Sin llamada cuando no encaja herramienta | 100,0 % | 100,0 % |
| GSM8K mediana de tokens de respuesta | 1.186 | 1.182 |
| MATH mediana de tokens de respuesta | 2.258 | 2.022 |
| ARC mediana de tokens de respuesta | 464 | 512 |

Nota del autor: conjuntos pequenos con ±4 puntos de error a 150 items y ±7 a 50; las cifras cercanas deben tratarse como empates. Las diferencias observadas (+4 en GSM8K, +2 en MATH, -2 en ARC, -2 en exact match) quedan dentro o muy cerca de ese margen.

## Requisitos de hardware

- VRAM para inferencia: el unico archivo publicado es Q4_K_M de 20,20 GB, por lo que se necesita aproximadamente 20 a 22 GB de VRAM o memoria unificada contando contexto y overhead.
- GPU recomendadas: NVIDIA L40S (host de la evaluacion), A100 40/80 GB, H100; en consumer, una RTX 4090 de 24 GB puede alojar el archivo justo, con margen escaso para contexto largo.
- No cabe en los dispositivos THOX propios: la tarjeta advierte explicitamente de que ThoxMini y ThoxClip tienen 12 GB de RAM, insuficientes para el archivo de 20,2 GB; se requiere PC o GPU.
- Opciones de despliegue: Ollama (publicado como Thox-ai/thoxmesh-32b), llama.cpp y cualquier runtime compatible con GGUF; las etiquetas del repositorio mencionan gguf, llama.cpp, ollama y on-device.
- Latencia y throughput: 4,87 tok/s en generacion long-form medida en un host compartido, cifra que el autor presenta como suelo; la prueba de humo registro 3/3 en preguntas de fabrica y 8/8 en grounding del Knowledge Pack.
- Almacenamiento: 20,20 GB para el archivo GGUF, a verificar mediante SHA256 3291abe70f16ee9682de7bfae08db5373ea9d6497e614aaad63340ad421d6312.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-32B | 32B dense | no disponible | GSM8K 96,0 %; MATH 66,0 %; ARC-C 96,0 %; exact match tool 66,0 % (50 items) | apache-2.0 | GGUF en Ollama y Hugging Face |
| Qwen/Qwen3-32B (modelo base) | 32B dense | no disponible | GSM8K 92,0 %; MATH 64,0 %; ARC-C 98,0 %; exact match tool 68,0 % (mismo arnes) | apache-2.0 segun el derivado | Hugging Face |
| ThoxMesh-30B-A3B | no disponible | no disponible | no disponible en esta informacion | no disponible | mencionado como variante MoE del mismo autor |

La comparativa con Qwen/Qwen3-32B no muestra una ventaja sistematica: dos tests suben, dos bajan y todos dentro del margen de error declarado, lo que es coherente con un derivado de solo configuracion. No hay datos publicados suficientes para comparar con otros derivados de Qwen3-32B.

## Limitaciones y advertencias

- No hay entrenamiento: cualquier mejora frente al base se atribuye a plantilla, configuracion y prompt de sistema, no a pesos nuevos; el autor lo declara como "packaging only".
- Evaluacion fragil: un unico run, 50 items por conjunto, margen de ±7 puntos; el repositorio no publica comparaciones con otros derivados ni con mediciones repetidas.
- Exact match de argumentos en tool calling del 66,0 %: no es seguro para automatizaciones sin validacion de esquema y argumentos.
- Multilingue no soportado de forma declarada: la tarjeta limita los idiomas a ingles, lo que puede degradar el rendimiento en castellano pese a la capacidad multilingue del base.
- Longitud de contexto no especificada en esta informacion: hay que consultar la ficha de Qwen3-32B para dimensionar prompts largos.
- Throughput de 4,87 tok/s en host compartido: inadecuado para interaccion en tiempo real sin GPU dedicada.
- Tamano del repositorio de Hugging Face de 0,0 GB y cero descargas: los pesos se obtienen desde Ollama, no desde este repositorio; conviene verificar el pin del modelo base al desplegar.
- Licencia apache-2.0 heredada del base: permite uso comercial, pero el usuario debe revisar tambien los terminos del modelo Qwen3-32B subyacente.
- Riesgo de alucinacion propio de un modelo de lenguaje de 32B, atenuado solo dentro del Knowledge Pack versionado; fuera de el no hay garantia de grounding.
- Las afirmaciones de la tarjeta anterior no fueron re-medidas por el autor, segun su propio aviso.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxmesh-32b`
