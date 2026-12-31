# TandK-Cybernetics/Junior-6-GGUF

## Resumen

Junior 6 es un modelo de generacion de texto en ingles entrenado desde cero por Christopher Rehm (TandK-Cybernetics) sobre el dataset TinyStories de Ronen Eldan. Esta publicacion concreta, Junior-6-GGUF, es la conversion a formato GGUF en precision completa (FP32) del modelo original en safetensors, pensada para ejecutarse con llama.cpp en CPU o GPU.

Se trata de un transformer de seis bloques con 5.032.448 parametros, una ventana de contexto de solo 128 tokens y un unico idioma soportado (ingles). La model card indica que corresponde a la epoca 118 de entrenamiento y que no dispone de plantilla de chat: debe usarse como completado de texto puro. El repo ocupa 0,0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia es acotada y educativa: sirve como ejemplo minimo reproducible de entrenamiento y cuantizacion de un modelo de lenguaje, no como alternativa competitiva a modelos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 bloques |
| Parametros totales | 5.032.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | conversion completa en FP32 a GGUF (no se listan otros niveles de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (FP32); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

Transformer de seis bloques de atencion, entrenado desde cero y no derivado de un modelo preentrenado. En los metadatos del Hub figuran 5.032.448 parametros de pesos completos. Segun la model card, el checkpoint GGUFs corresponde a la epoca 118 del entrenamiento del modelo base Junior-6.

El dataset de entrenamiento es roneneldan/TinyStories, un corpus sintetico de cuentos infantiles cortos generado con GPT-3.5/GPT-4 y disenado para estudiar la aparicion de capacidades en modelos pequenos. No se documenta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruccion. La model card no describe innovaciones tecnicas (decodificacion especulativa, atencion lineal, MoE, SSM) mas alla del propio transformer de 6 bloques.

## Capacidades

- Completado de texto en ingles, orientado a continuaciones de cuentos infantiles.
- Generacion autoregresiva simple; la model card indica que debe usarse como completado de texto crudo.
- No dispone de plantilla de chat, por lo que no soporta turnos de conversacion ni formato de mensajes.
- No se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de agentes ni razonamiento multi-paso.
- No se documentan vision, audio ni modos de razonamiento extendido.
- Monolingue: solo ingles.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: el modelo reproduce el flujo completo de un transformer de 6 bloques entrenado sobre TinyStories, util en cursos y tutoriales de machine learning.
- Prueba de pipeline de conversion a GGUF: permite verificar herramientas de conversion FP32 y ejecucion con llama.cpp en un entorno controlado.
- Ejercicios de evaluacion comparativa de extremo a extremo: con 5 millones de parametros y 128 tokens de contexto, sirve para validar infraestructura de evaluacion (perplejidad, muestreo, temperatura) en coste minimo.
- Prototipado de interfaces de completado de texto: puede integrarse en scripts simples con llama-cli o el servidor de llama.cpp para mostrar generacion autoregresiva en tiempo real.
- Experimentos docentes sobre memorizacion y repeticion: la model card advierte que tiende a repetir frases del entrenamiento, lo que lo convierte en un caso practico de estudio de comportamiento generativo.
- Pruebas de despliegue en CPU: al ser un modelo de 5 millones de parametros en FP32, cabe en cualquier entorno y permite ensayar servidores llama.cpp sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que se probo con el servidor llama.cpp en CPU sobre cinco prompts cortos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en FP32 (5.032.448 parametros ocupan aproximadamente 20 MB); cabe en CPU sin requerimientos relevantes.
- GPU recomendadas: no se especifican; cualquier GPU es suficiente y el modelo funciona en CPU.
- Cabe en cualquier GPU de consumo y en CPUs sin capacidad de calculo dedicada.
- Opciones de despliegue: llama-cli y servidor de llama.cpp (probados por el autor en CPU); cualquier runtime compatible con GGUF (por ejemplo Ollama) puede cargarlo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Junior-6-GGUF (este) | 5.032.448 | 128 | MIT | GGUF em Hugging Face |
| Alternativas TinyStories | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte que el modelo puede repetir frases del entrenamiento, inventar hechos y generar texto inapropiado.
- Ventana de contexto muy reducida (128 tokens), insuficiente para tareas que requieran memoria extensa.
- Solo ingles; no se garantiza comportamiento en otros idiomas, incluidos textos con acentos o caracteres no ingleses.
- Sin plantilla de chat: la aplicacion debe enviar prompts crudos de completado.
- Capacidad de razonamiento y precision factual muy limitadas por el tamano (5 millones de parametros) y el corpus sintetico de cuentos infantiles.
- Riesgo de alucinacion alto y comportamiento poco controlable fuera del dominio de TinyStories.
- Licencia MIT: permite uso comercial y modificaciones con aviso de licencia y copyright; se recomienda revisar THIRD_PARTY.md para las condiciones de datos y software entrenados.

## Enlaces

- Modelo GGUF: https://huggingface.co/TandK-Cybernetics/Junior-6-GGUF
- Modelo base (safetensors y scripts de entrenamiento): https://huggingface.co/TandK-Cybernetics/Junior-6
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia MIT: https://huggingface.co/TandK-Cybernetics/Junior-6-GGUF/blob/main/LICENSE
- Avisos de datos y software: https://huggingface.co/TandK-Cybernetics/Junior-6-GGUF/blob/main/THIRD_PARTY.md
- Informe de investigacion: https://huggingface.co/TandK-Cybernetics/Junior-6-GGUF/blob/main/research/REPORT.md
