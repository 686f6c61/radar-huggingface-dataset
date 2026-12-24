# Xylolabs/Llama-3.2-3B-Instruct-tt-model

## Resumen

Llama-3.2-3B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.2-3B-Instruct sobre aceleradores Tenstorrent Blackhole `P150` mediante los proyectos tensix-runner y tensix-kernels, sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No se trata de un modelo nuevo, sino de un bundle de pesos y scripts que empaqueta el modelo base de Meta en formato cuantizado bfp8-packed para hardware Tenstorrent.

El recurso resuelve un problema de portabilidad: llevar un transformer decoder-only de 3.210 millones de parametros (según especificaciones publicas del modelo base, no detalladas en esta ficha) desde GPUs convencionales hasta chips Blackhole usando el gestor `tt-model-manager`. Los pesos se cargan desde el repositorio Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix, con un tamaño de 3,79 GB en `bfp8-packed/`.

Es relevante ahora porque amplía el ecosistema de inferencia open source más allá de CUDA: ofrece un camino reproducible (`tt-model pull`, `tt-model serve`, `tt-model check`) para desplegar un instruct model de 3B en QuietBox 2, con métricas de rendimiento publicadas y soporte de tool calling. Su licencia es la Llama 3.2 Community License, con scripts y servidor bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, segun modelo base); no se detalla en la informacion disponible mas alla de indicar formato bfp8-packed |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Llama-3.2-3B-Instruct, sin cifra explicita en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4224 tokens segun la limitacion del servidor (`max_model_len = 4224`); el modelo base soporta mas, pero no se especifica aqui |
| Tipos de cuantizacion | bfp8-packed (bfp8 con empaquetado) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama3.2 (Llama 3.2 Community License); scripts y servidor Apache-2.0 |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`, 3,79 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento propio: reutiliza el modelo base meta-llama/Llama-3.2-3B-Instruct. La model card no documenta la arquitectura interna ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí describe es la pila de ejecución: tensix-runner y tensix-kernels con commits fijados en `install.sh`, `ttnn==0.83.0`, y un servidor HTTP compatible con OpenAI. Los pesos se sirven desde Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix, revisión `fc5bb6f1af86`, en `bfp8-packed/`.

La innovación técnica se centra en el backend: inferencia sobre Blackhole `P150`, `p300` (2 chips) y `p300x2` (4 chips) con cuantización bfp8-packed en tensores empaquetados, y compilación de kernels TT-NN en el primer arranque. La model card advierte que el primer lanzamiento tardó 6 minutos en 4 núcleos de Ryzen 9 9950X (compilación) y el segundo 42 segundos. No se describe decodificación especulativa, atención lineal ni otras técnicas de latencia.

## Capacidades

- Generación de texto mediante pipeline `text-generation`, con servidor HTTP compatible con OpenAI.
- Soporte de tool calling: la model card incluye el comando `tt-model check --tools`, lo que indica verificación de llamadas a herramientas.
- Capacidades del modelo base Llama-3.2-3B-Instruct (instrucciones, razonamiento y generación), siempre que se ejecute con el servidor; no se detalla más.
- Multilingüismo: no disponible en la información proporcionada.
- Modo de pensamiento o etiquetas think: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Asistente interno en servidor local con hardware Tenstorrent: ejecutar `tt-model serve` en una QuietBox 2 para atender peticiones compatibles con OpenAI desde una aplicación existente, aprovechando el formato bfp8-packed y el bajo consumo (76,2 W en `p150` medido).
- Prototipado de pipelines de agentes con tool calling: el soporte `--tools` permite validar llamadas a funciones y agentes multi-paso en una plataforma Blackhole sin GPU NVIDIA.
- Evaluación de hardware Blackhole para equipos de ML: usar las métricas publicadas (TTFT 87,6 ms en p150 con ISL 512/OSL 128) para comparar coste por token (0,665 J/tok en p150 frente a 1,232 J/tok en p300x2).
- Despliegue aislado en entornos con restricciones de licencia y hardware: el bundle incluye scripts Apache-2.0 y pesos con Llama 3.2 Community License, útil en laboratorios que quieren trazabilidad de la cadena de licencias.
- Generación de código y documentación en aplicaciones internas de llmops: el servidor compatible con OpenAI permite conectar herramientas ya integradas con endpoints `/v1` y comprobar latencia en un solo chip P150 o en un p300 de 2 chips.
- Benchmarking de kernels TT-NN: usar los perfiles `p150`, `p300` y `p300x2` para medir throughput (`pp` de 5.845,9 a 10.168,0 tokens/s y `tg` de 103,03 a 165,14 tokens/s) y comparar cuantizaciones bfp8-packed.
- Validación de calidad de pesos bfp8-packed: el repositorio hermano Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix publica divergencia KL y precisión de verificación de respuestas, lo que permite aprobar un modelo cuantizado antes de llevarlo a producción.

## Benchmarks y rendimiento

La model card publica una tabla de rendimiento de servidor, no benchmarks de calidad (MMLU, HumanEval, GSM8K no aparecen). Los datos medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) son:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 87,6 | 5.845,9 | 103,03 | 76,2 | 0,665 | 1 chip, bfp8-packed (d4096: 91,61) |
| p300 | 512 | 128 | 1 | 61,0 | 8.398,7 | 159,79 | 135,0 | 0,797 | 2 chips, bfp8-packed (d4096: 136,20) |
| p300x2 | 512 | 128 | 1 | 50,4 | 10.168,0 | 165,14 | 221,5 | 1,232 | 4 chips, bfp8-packed (d4096: 142,95) |

No se publican MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- GPU/acelerador: Blackhole `P150` (1 chip), `p300` (2 chips) o `p300x2` (4 chips) en QuietBox 2 (4x `p300c`, 180 W TDP).
- Sistema: Linux x86_64, TT-KMD >= 2.11, y el gestor `tt-model` del repositorio tenstorrent/tt-model-manager; SFPI 7.96.0 se instala en el venv del bundle si es necesario.
- VRAM/tamaño de pesos: directorio `bfp8-packed/` de 3,79 GB.
- Compatibilidad con GPU de consumo: no disponible; el bundle está orientado exclusivamente a hardware Tenstorrent, no a RTX 4090 ni GPUs NVIDIA.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`; servidor HTTP compatible con OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia: primer arranque 6 minutos (compilación de kernels TT-NN) y posterior 42 segundos, medidos en 4 núcleos de Ryzen 9 9950X.
- Throughput: según la tabla de benchmarks (103,03 tok/s de generación en p150; 165,14 tok/s en p300x2).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de otros bundles para Tenstorrent Blackhole en la información proporcionada. La comparativa se limita a datos de despliegue de este mismo modelo sobre distintos perfiles de hardware y a la alternativa del repositorio de pesos cuantizados:

| Elemento | Perfil/Recurso | Chips | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Llama-3.2-3B-Instruct-tt-model | p150 / p300 / p300x2 | 1 / 2 / 4 | llama3.2 | Hugging Face, 0 descargas |
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix | pesos `bfp8-packed/` | no aplica | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | GPU convencional | no aplica | llama3.2 | Hugging Face |

## Limitaciones y advertencias

- Servidor de una sola petición simultánea (`max_num_seqs = 1`) y contexto máximo de 4224 tokens (`max_model_len = 4224`), lejos del contexto completo del modelo base.
- Compilación de kernels TT-NN en el primer arranque: 6 minutos medidos, lo que retrasa el arranque en frío y afecta a despliegues efímeros.
- Dependencia estricta de hardware: requiere Blackhole `P150` o `p300c`, TT-KMD >= 2.11, Linux x86_64 y `ttnn==0.83.0`; no hay ejecución en GPU de consumo ni en CPU documentada.
- Calidad de la cuantización bfp8: la model card remite a divergencia KL y precisión de verificación de respuestas en el repo hermano, pero no incluye cifras en esta ficha; queda mitigado por la publicación de esas métricas, sin detallar.
- Idiomas y sesgos del modelo base no verificados en la información disponible.
- Licencia: los pesos están bajo Llama 3.2 Community License y su Acceptable Use Policy; los scripts y el servidor bajo Apache-2.0. Es obligatorio cumplir la política de uso aceptable para uso comercial.
- Marcas comerciales: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación del modelo base no evaluado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Licencia Llama 3.2 (archivo del repo): LLAMA_LICENSE.txt
- Política de uso aceptable: USE_POLICY.md
- Licencia Apache-2.0 de scripts y servidor: LICENSE
