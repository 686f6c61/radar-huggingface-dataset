# Xylolabs/Phi-4-reasoning-tt-model

## Resumen

Phi-4-reasoning-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de razonamiento Phi-4-reasoning de Microsoft sobre aceleradores Tenstorrent Blackhole, en concreto sobre una unica chip P150. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada que combina pesos cuantizados en formato bfp4-packed (11,04 GB) con el runtime tensix-runner y los kernels tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo base, microsoft/Phi-4-reasoning, es un transformer denso de la familia Phi-4 orientado a tareas de razonamiento de varios pasos mediante el uso de etiquetas think en la salida. La contribucion de Xylolabs es hacer viable su ejecucion en hardware Tenstorrent de consumo y de estacion de trabajo (QuietBox 2), con metricas publicadas de latencia, throughput y consumo energetico para configuraciones de 1, 2 y 4 chips.

Es relevante ahora porque amplia el ecosistema de inferencia de modelos de razonamiento mas alla de GPU NVIDIA y AMD, ofreciendo una alternativa de bajo consumo (91,2 W en P150) con un servidor compatible con OpenAI que se integra en flujos de agentes y herramientas existentes via tt-model.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning); runtime Tensix sobre ttnn 0.83.0 |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Phi-4-reasoning) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens en el servidor incluido (max_model_len = 4224) |
| Tipos de cuantizacion | bfp4-packed (4 bits, formato Block Floating Point de Tenstorrent) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos del modelo base); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | bfp4-packed (directorio bfp4-packed/, 11,04 GB); servidor HTTP compatible con API OpenAI |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-reasoning es un transformer denso disenado para razonamiento explicito, con decodificacion que produce cadenas de razonamiento delimitadas mediante etiquetas think antes de la respuesta final. Xylolabs no reentrena el modelo: empaqueta los pesos en cuantizacion bfp4-packed, un formato de 4 bits basado en Block Floating Point pensado para la arquitectura Tensix de Tenstorrent, y los ejecuta mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0 con un servidor HTTP compatible con OpenAI.

La distribucion fija las versiones de las dependencias (commits anotados en install.sh) y requiere SFPI 7.96.0, que install.sh provisiona en el entorno virtual del bundle si es necesario. Los pesos se cargan desde el repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix (revision b5f083d6780b). No se han publicado en la model card datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto con razonamiento explicito de varios pasos mediante etiquetas think.
- Razonamiento matematico, logico y cientifico heredado de Phi-4-reasoning.
- Generacion y comprension de codigo (capacidad del modelo base; no verificada en la model card).
- Servidor HTTP compatible con la API de OpenAI, lo que permite usar clientes y SDK existentes sin cambios.
- Integracion con el gestor tt-model (pull, serve, check, stop) y con el catalogo tt-model-catalog.
- Conservacion de etiquetas de herramienta en las respuestas tras el cambio del 27 de diciembre de 2026 (tool tags in answers kept), lo que sugiere soporte de tool calling en el servidor.
- Ejecucion en configuraciones de 1, 2 y 4 chips Blackhole (perfiles p150, p300 y p300x2).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de razonamiento en local: desplegar el modelo con tt-model serve y consumirlo desde cualquier cliente compatible con OpenAI para resolver problemas matematicos o logicos paso a paso, aprovechando la decodificacion con cadenas de razonamiento explicitas.
- Agentes de codigo con bajo consumo: integrar el servidor en flujos de agentes mediante el prompt de arranque publicado, usando la compatibilidad con tool calling para invocar herramientas locales sin salir de la maquina.
- Evaluacion de hardware Tenstorrent: medir throughput (hasta 78,86 tok/s en p300x2 con ISL 512 y OSL 128) y consumo energetico (91,2 W en P150) para comparar con alternativas GPU en cargas de un solo usuario.
- Prototipado en estacion de trabajo: usar una unica Blackhole P150 (TTFT 322,6 ms con ISL 512) como endpoint de razonamiento personal en un entorno Linux x86_64 sin GPU dedicada.
- Ensayos de cuantizacion de 4 bits: evaluar la perdida de precision de bfp4-packed frente a los pesos originales usando las metricas de divergencia KL y exactitud de respuesta publicadas en el repositorio Tensix.
- Razonamiento por lotes de un solo usuario: generar explicaciones paso a paso para documentos o ejercicios, aceptando la restriccion de max_num_seqs = 1 del servidor.
- Educacion y demostraciones: mostrar en directo como un modelo con etiquetas think descompone un problema, con la latencia de primera token en torno a 0,1-0,3 segundos segun el perfil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de inferencia medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0) con ISL 512, OSL 128 y 1 usuario:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 322,6 | 1.587,1 | 38,85 | 91,2 | 2,194 | 1 chip bfp4-packed (d4096: 35,96) |
| p300 | 512 | 128 | 1 | 149,5 | 3.425,9 | 65,48 | 165,2 | 2,351 | 2 chips bfp4-packed (d4096: 58,80) |
| p300x2 | 512 | 128 | 1 | 122,0 | 4.198,0 | 78,86 | 248,9 | 3,285 | 4 chips bfp4-packed (d4096: 65,37) |

Las metricas de calidad del modelo cuantizado (divergencia KL y exactitud de respuesta) se remiten al repositorio Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix y no se incluyen en la model card.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent Blackhole, como minimo una chip P150; tambien soportado en configuraciones de 2 y 4 chips (p300 y p300x2).
- Memoria: los pesos ocupan 11,04 GB en bfp4-packed, lo que condiciona el espacio necesario en la memoria del chip; no se especifica VRAM equivalente para GPU.
- Entorno de host: Linux x86_64 con TT-KMD >= 2.11 y tt-model.
- Consumo: 91,2 W en un chip P150, 165,2 W con dos chips y 248,9 W con cuatro chips (medido en QuietBox 2 con p300c a 180 W TDP).
- Opciones de despliegue: servidor HTTP compatible con OpenAI incluido en el bundle, gestionado con tt-model pull/serve/check/stop; no se mencionan vLLM clasico, llama.cpp, Ollama ni TGI para este hardware.
- Compilacion de kernels: el primer arranque compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.
- Throughput y latencia estimados: ver tabla de rendimiento (TTFT de 122,0 a 322,6 ms y tg de 38,85 a 78,86 tok/s para un usuario).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros despliegues de Phi-4-reasoning ni con modelos de la misma categoria en hardware Tenstorrent o alternativo.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (max_num_seqs = 1): no apto para cargas concurrentes sin modificar el despliegue.
- Longitud de contexto limitada a 4.224 tokens en el servidor incluido (max_model_len = 4224).
- La primera ejecucion compila kernels TT-NN por longitud de prompt en .tt-cache, lo que puede penalizar inicios en frio y cambios de longitud de entrada.
- Ids de idioma no disponibles: no se puede verificar el alcance multilingue del modelo.
- Riesgo de alucinacion propio de los modelos de razonamiento con cadenas think, agravado por la cuantizacion bfp4; conviene revisar la divergencia KL y la exactitud de respuesta del repositorio Tensix antes de usar en produccion.
- Restricciones de licencia: los pesos siguen la licencia MIT de microsoft/Phi-4-reasoning, mientras que los scripts y el manifiesto del bundle son Apache-2.0; ambos permiten uso comercial, pero requiere conservar avisos de licencia.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia de versiones fijas (ttnn 0.83.0, SFPI 7.96.0, TT-KMD >= 2.11): actualizaciones del entorno pueden romper la compatibilidad del bundle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Pesos cuantizados: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model: https://github.com/tenstorrent/tt-model-manager
- Activos graficos de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
