# Xylolabs/Speed-2-Decider-tt-model

## Resumen

Speed-2-Decider-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de generacion de texto sKT-Ai-Labs/Speed-2-Decider sobre hardware Tenstorrent Blackhole, concretamente en una unica chip P150 y tambien en configuraciones QuietBox 2. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos cuantizados en formato bfp8-packed (0,94 GB) que se sirve mediante una API HTTP compatible con OpenAI a traves de tensix-runner y tensix-kernels sobre ttnn==0.83.0.

La relevancia de esta ficha es practica: ofrece una ruta reproducible para ejecutar modelos abiertos en aceleradores no-GPU (Tensix/Blackhole) con un flujo gestionado por tt-model-manager (`pull`, `serve`, `check`, `stop`). El rendimiento reportado en un perfil p150 de una chip es de 60,8 ms de TTFT con ISL 512 y OSL 128, 8.426,5 tokens/s de prefill, 645,21 tokens/s de generacion y 41,3 W de consumo, con 0,063 J/tok.

La arquitectura, el numero de parametros, la longitud de contexto nativa del modelo base y sus capacidades no se detallan en la informacion disponible; la unica cota de contexto observada es el limite del servidor (`max_model_len = 4224`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion relativa al modelo base; el artefacto es un bundle de despliegue para Tenstorrent Blackhole que usa tensix-runner y tensix-kernels sobre ttnn==0.83.0 |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; el servidor OpenAI-compatible limita `max_model_len` a 4224 |
| Tipos de cuantizacion | bfp8-packed (pesos en `bfp8-packed/`, 0,94 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos sujetos a la licencia del modelo base sKT-Ai-Labs/Speed-2-Decider, tambien Apache-2.0 |
| Formato de pesos | bfp8-packed; los pesos se cargan desde Xylolabs/Speed-2-Decider-Tenstorrent-Tensix (revision `41e794e76827`) |

## Arquitectura y entrenamiento

El modelo base es sKT-Ai-Labs/Speed-2-Decider, del que esta ficha solo conoce la referencia y la etiqueta `base_model:finetune`, lo que indica que se trata de un fine-tune de otro modelo. No hay informacion disponible sobre el tipo de arquitectura (transformer, MoE, hibrido o SSM), el numero de capas, cabezas o dimensiones del modelo, ni sobre tokens de entrenamiento, composicion del dataset o tecnicas de alineamiento como RLHF o DPO.

La aportacion tecnica de este repositorio es de inferencia: empaqueta el modelo en bfp8-packed para ejecutarse en una chip Blackhole P150 mediante tensix-runner y tensix-kernels con versiones de commit fijadas en `install.sh`, sobre `ttnn==0.83.0`, y lo expone como servidor HTTP compatible con OpenAI. El repositorio asociado Xylolabs/Speed-2-Decider-Tenstorrent-Tensix publica metricas de divergencia KL y de exactitud de respuesta, segun indica la model card, aunque esos valores no se han incluido en la informacion disponible.

## Capacidades

- Generacion de texto mediante un servidor HTTP compatible con la API de OpenAI, desplegable con tt-model-manager.
- Ejecucion en aceleradores Tenstorrent Blackhole P150 (una chip) y en QuietBox 2 con cuatro Blackhole p300c (perfil observado en las mediciones).
- Servicio de una sola peticion simultanea (`max_num_seqs = 1`) con hasta 4224 tokens de contexto de modelo.
- Conservacion de etiquetas de tool en las respuestas, segun el changelog del 2026-12-27; la model card no detalla el mecanismo completo de function calling.
- Cache de kernels TT-NN por longitud de prompt en `.tt-cache`, que se compila en el primer arranque.
- Capacidades multilingues, vision, audio, razonamiento avanzado o modo think: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos abiertos en aceleradores Tenstorrent: usar `tt-model pull` y `tt-model serve` para levantar un endpoint OpenAI-compatible y comparar latencia y consumo frente a GPU en tareas de generacion de texto.
- Prototipado de asistentes de texto de una sola conversacion: el servidor admite una secuencia activa con hasta 4224 tokens, suficiente para prompts de instruccion y respuestas cortas en pruebas internas.
- Pruebas de integracion con SDKs de OpenAI: al exponer `/port 20000` como endpoint compatible, se puede conectar `openai`, LangChain o cualquier cliente que hable el protocolo sin adaptadores.
- Automatizacion de CI para regresion de checkpoints: el comando `tt-model check "Say hello in one sentence."` sirve como smoke test tras cada actualizacion del bundle o del modelo base.
- Investigacion sobre cuantizacion bfp8 en silicio Tensix: el bundle permite medir divergencia respecto al checkpoint original y consumo energetico por token (0,063 J/tok en el perfil p150).
- Despliegue en entornos de bajo presupuesto energetico: 41,3 W en el perfil p150 lo hace adecuado para nodos edge o equipos de laboratorio con limites de potencia, siempre con un unico usuario concurrente.
- Pruebas de generacion con tool tags: el changelog indica que las etiquetas de herramienta se conservan en las respuestas, por lo que sirve para validar parsers de function calling en cliente.

## Benchmarks y rendimiento

La model card solo publica un perfil de rendimiento de inferencia, no resultados academicos tipo MMLU, HumanEval o GSM8K. El perfil se ha medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn==0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 60,8 | 8.426,5 | 645,21 | 41,3 | 0,063 | 1-chip bfp8-packed; con d4096 la generacion baja a 577,58 tokens/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card remite a Xylolabs/Speed-2-Decider-Tenstorrent-Tensix para divergencia KL y exactitud de respuesta, sin cifras en este repositorio.

## Requisitos de hardware

- Hardware obligatorio: Blackhole P150 (1 chip), Linux x86_64 y TT-KMD >= 2.11. No se ejecuta en GPU convencionales.
- Mediciones realizadas en QuietBox 2 con 4x Blackhole p300c, 180 W TDP; el perfil p150 reporta 41,3 W.
- Memoria: el bundle de pesos bfp8-packed ocupa 0,94 GB; no se especifica el pico de memoria en el chip.
- Software: tt-model-manager, ttnn==0.83.0, SFPI 7.96.0 (instalado automaticamente por `install.sh` en el venv del bundle si falta).
- Despliegue: `tt-model pull Xylolabs/Speed-2-Decider-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. La etiqueta `vllm` aparece en los tags del repositorio, pero no se detalla la integracion.
- Latencia y throughput: TTFT 60,8 ms con ISL 512; prefill 8.426,5 tokens/s; generacion 645,21 tokens/s con OSL 128 y un usuario.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.
- Concurrencia: `max_num_seqs = 1`, sin batching multi-usuario.

## Comparativa con modelos similares

No hay datos disponibles sobre los parametros, contexto o resultados de calidad del modelo base sKT-Ai-Labs/Speed-2-Decider ni de alternativas comparables. La comparativa se limita a la dimension de despliegue.

| Criterio | Speed-2-Decider-tt-model | Inferencia en GPU con vLLM | No disponible |
|---|---|---|---|
| Hardware | Blackhole P150 / QuietBox 2 | GPU NVIDIA/AMD | No disponible |
| Formato de pesos | bfp8-packed (0,94 GB) | safetensors, GGUF, AWQ/GPTQ | No disponible |
| Concurrencia | max_num_seqs = 1 | batching continuo | No disponible |
| Contexto servido | 4224 tokens | Segun modelo base | No disponible |
| Licencia | Apache-2.0 | Depende del modelo base | No disponible |
| Consumo | 41,3 W (p150) | No disponible | No disponible |

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no apto para cargas de produccion con varios usuarios simultaneos.
- Contexto limitado a 4224 tokens en el servidor, independientemente de la ventana nativa del modelo base.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, con latencia adicional y posible crecimiento de disco.
- No hay informacion sobre sesgos, calidad multilingue, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- El rendimiento reportado se midio en QuietBox 2 con p300c; el perfil p150 corresponde a una chip y la model card no detalla condiciones de reproducibilidad completas (temperatura, version de driver, fecha).
- Dependencia de versiones concretas: ttnn==0.83.0, TT-KMD >= 2.11, SFPI 7.96.0 y commits fijados en `install.sh`; mezclar versiones puede romper la inferencia.
- Licencia Apache-2.0 para scripts y manifiesto y pesos; conviene verificar las condiciones del modelo base sKT-Ai-Labs/Speed-2-Decider antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 2026-12-20 y actualizado el 2026-12-27, por lo que el soporte y la comunidad son minimos.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/Xylolabs/Speed-2-Decider-tt-model
- Pesos en Tenstorrent Tensix: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
