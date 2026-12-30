# Xylolabs/Arete-27B-tt-model

## Resumen

Arete-27B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo de lenguaje NousResearch/Arete-27B sobre aceleradores Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una integración de inferencia: scripts, manifiesto y kernels que permiten servir los pesos originales de Arete-27B en hardware Tensix con un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente tiene 27.000 millones de parámetros y una ventana de contexto limitada en esta integración a 4.224 tokens (`max_model_len = 4224`). Los pesos se almacenan en formato bfp4-packed (block floating point de 4 bits) y ocupan 18,57 GB. La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos de escala 27B en un único chip Blackhole P150 con 84,9 W de consumo medido, abriendo la puerta a despliegues de IA local de bajo consumo energético.

La integración expone un servidor monousuario (`max_num_seqs = 1`), con soporte de tool calling y un modo de razonamiento desactivable mediante plantilla de chat. El proyecto se distribuye bajo licencia Apache-2.0 y está orientado a entornos Linux x86_64 con el driver TT-KMD 2.11 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NousResearch/Arete-27B); pesos en bfp4-packed |
| Parametros totales | 27.000 millones (según nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens en esta integración (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4-packed (block floating point de 4 bits); 18,57 GB de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts, manifiesto y pesos) |
| Formato de pesos | bfp4-packed (repositorio Xylolabs/Arete-27B-Tenstorrent-Tensix, commit `962cabafe99d`) |

## Arquitectura y entrenamiento

Arete-27B-tt-model no añade entrenamiento propio: empaqueta el modelo base NousResearch/Arete-27B para su ejecución sobre la pila software de Tenstorrent. La inferencia se realiza con `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre `ttnn==0.83.0`, que gestiona la compilación de kernels TT-NN por longitud de prompt en un directorio `.tt-cache` durante el primer arranque.

Los pesos se cuantizan a bfp4-packed, un formato de coma flotante por bloques de 4 bits optimizado para las unidades Tensix. El modelo se sirve mediante un servidor HTTP compatible con OpenAI con `max_num_seqs = 1`. El modo de razonamiento viene desactivado por defecto y se activa pasando `"chat_template_kwargs": {"enable_thinking": true}` en la petición. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en modo servidor compatible con la API de OpenAI.
- Tool calling y function calling: la model card cita `tt-model check --tools` y un cambio reciente que preserva los tipos de argumento en las llamadas a herramientas.
- Modo de razonamiento (etiquetas think) activable por petición; desactivado por defecto.
- Salida en streaming, con soporte de listas y ocultación de cadenas de parada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modelo únicamente de texto (`pipeline_tag: text-generation`); sin visión ni audio documentados.

## Casos de uso

- Atención al cliente local: el servidor OpenAI-compatible permite conectar un modelo de 27B a un chatbot corporativo con privacidad de datos, aunque limitado a 4.224 tokens de contexto y un usuario concurrente.
- Asistente de programación en estación de trabajo: con tool calling habilitado, el modelo puede invocar funciones de shell o editores en flujos de trabajo de un único desarrollador sobre hardware Blackhole.
- Investigación en eficiencia energética: con 3,877 J/token medidos en P150 y 84,9 W de consumo, es un banco de pruebas para estudiar coste energético por token en modelos de 27B.
- Despliegue en borde con hardware QuietBox 2: el perfil p300x2 sirve 49,41 tokens/s con 4 chips Blackhole, adecuado para entornos donde no se dispone de GPU NVIDIA.
- Validación de tool calling en pipelines de IA: `tt-model check --tools` permite verificar de forma reproducible el comportamiento de function calling antes de integrarlo en agentes.
- Prototipado de razonamiento con modo think: activar `enable_thinking` por petición permite comparar respuestas con y sin cadena de razonamiento en tareas de análisis.
- Servicio de un único inquilino para documentos confidenciales: el límite de un usuario concurrente y el despliegue local encajan en escenarios de cumplimiento estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí documenta rendimiento de inferencia medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 502,5 | 1.019,0 | 21,09 | 84,9 | 3,877 | 1 chip, bfp4-packed (d4096: 20,58) |
| p300 | 512 | 128 | 1 | 319,8 | 1.601,1 | 31,90 | 143,4 | 4,267 | 2 chips, bfp4-packed (d4096: 31,38) |
| p300x2 | 512 | 128 | 1 | 235,3 | 2.176,3 | 49,41 | 262,2 | 4,971 | 4 chips, bfp4-packed (d4096: 48,67) |

Para divergencia KL y precisión en comprobaciones de respuesta, la model card remite al repositorio Xylolabs/Arete-27B-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: al menos 1 chip Tenstorrent Blackhole P150 (perfil p150). Escalable a 2 chips (p300) y 4 chips (p300x2).
- Software: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` y `ttnn==0.83.0`. `install.sh` instala SFPI 7.96.0 en el entorno virtual del bundle si hace falta.
- Memoria: 18,57 GB de pesos bfp4-packed; no se especifica VRAM/HBM mínima adicional en la información disponible.
- No cabe en GPU consumer NVIDIA: el backend es exclusivamente Tenstorrent Tensix.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`; no se documentan vLLM, llama.cpp, Ollama ni TGI como alternativas reales (la etiqueta `vllm` aparece pero el servidor descrito es OpenAI-compatible propio).
- Rendimiento: 21,09 tokens/s en P150, 31,90 en P300, 49,41 en P300x2 (generación); TTFT de 502,5 / 319,8 / 235,3 ms respectivamente.
- Compilación: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste de arranque inicial no cuantificado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni de calidad ni de rendimiento en hardware equivalente). La comparación cualitativa con el modelo base original sí es posible:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-tt-model | 27B | 4.224 tokens (esta integración) | Apache-2.0 | bfp4-packed | Hugging Face + tt-model-manager |
| NousResearch/Arete-27B | 27B | no disponible | Apache-2.0 | pesos originales | Hugging Face |
| Alternativas de 27B en GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto reducido a 4.224 tokens en esta integración, muy por debajo de lo habitual en modelos de 27B.
- Concurrencia limitada a un único usuario (`max_num_seqs = 1`); no apto para cargas multiinquilino.
- Requiere hardware específico Tenstorrent Blackhole y driver TT-KMD >= 2.11; no funciona en GPU NVIDIA ni en CPU.
- La primera petición compila kernels TT-NN por longitud de prompt, lo que introduce latencias de arranque no cuantificadas.
- Cuantización bfp4 de 4 bits: la model card no publica datos de pérdida de calidad en esta ficha (remite al repositorio de pesos para KL y precisión).
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados y sesgos no documentados.
- Falta de personalidad jurídica con Tenstorrent: proyecto comunitario independiente, no afiliado ni patrocinado; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache-2.0 permite uso comercial, pero los pesos dependen de la licencia del modelo base NousResearch/Arete-27B (también Apache-2.0).
- El modelo no aporta benchmark de calidad; no debe asumirse ninguna capacidad sin verificación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-tt-model
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/arete-27b-tt-model/
- tenstorrent/tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets y contexto): https://github.com/XylolabsInc/tensix-bfp-gptq
