# Xylolabs/Sico-GUI-4B-tt-model

## Resumen

Sico-GUI-4B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo microsoft/Sico-GUI-4B (4.000 millones de parametros, familia Qwen3) sobre aceleradores Tenstorrent Blackhole, en concreto sobre una unica tarjeta P150 y sobre configuraciones multimodulo p300 y p300x2. No es un modelo nuevo: es un bundle de scripts, manifiesto y pesos precompilados que habilita la inferencia del modelo base en hardware no NVIDIA mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0, expuesto como servidor HTTP compatible con OpenAI.

El interes practico reside en que ofrece una via de ejecucion soberana y de bajo consumo para un modelo de 4B orientado a interaccion con interfaz grafica, sobre un chip con TDP de 180 W y sin depender de CUDA. El paquete carga pesos en formato bfp8 (9,10 GB) desde el repositorio Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix y esta publicado bajo licencia MIT, heredada del modelo base.

Su utilidad inmediata es evaluar el rendimiento real de Blackhole en cargas de generacion de texto y tool calling, con cifras medidas y publicadas, antes de comprometer infraestructura en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3 (derivado de microsoft/Sico-GUI-4B) |
| Parametros totales | 4B (segun el nombre del modelo base; detalle arquitectonico exacto no disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (formato nativo Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y manifiesto del bundle Apache-2.0 |
| Formato de pesos | pesos precompilados en bfp8 (9,10 GB), cargados via tt-model-manager |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-4B pertenece a la familia Qwen3 y esta especializado en interaccion con interfaces graficas y generacion de texto. La model card del paquete no documenta el detalle de entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla si Sico-GUI-4B incorpora modos de razonamiento especificos, aunque el servidor del bundle expone un parametro `enable_thinking` en `chat_template_kwargs`, lo que indica que el modelo base soporta un modo de razonamiento opcional mediante etiquetas think, desactivado por defecto.

La contribucion tecnica del bundle es la compilacion de kernels TT-NN por longitud de prompt en un directorio `.tt-cache` durante el primer arranque, lo que amortiza el coste de compilacion en peticiones posteriores. El servidor es de peticion unica (`max_num_seqs = 1`) y la carga de pesos se resuelve desde el repositorio Tensix con commit fijado (`1a10d9281f81`), de modo que el despliegue es reproducible.

## Capacidades

- Generacion de texto en modo texto-a-texto: el bundle sirve exclusivamente el componente de texto, no vision ni imagen, pese al nombre orientado a GUI del modelo base.
- Tool calling y function calling: el servidor expone `tt-model check --tools` y, segun el changelog del 2026-12-30, conserva los tipos de los argumentos en las llamadas a herramientas.
- Razonamiento opcional mediante etiquetas think, activable por peticion con `"chat_template_kwargs": {"enable_thinking": true}`.
- Soporte de streaming en la API HTTP, con listas preservadas y cadenas de parada ocultas en las respuestas.
- Compatibilidad OpenAI HTTP, lo que permite conectarlo a clientes y frameworks que consumen la API estandar.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Evaluacion de hardware Tenstorrent en preproduccion: desplegar el bundle sobre una P150 y medir TTFT, throughput y consumo energetico con el perfil publicado (ISL 512, OSL 128, un usuario) antes de decidir una compra o migracion.
- Automatizacion de agentes con herramientas: el soporte de tool calling con tipos de argumento preservados permite integrar el modelo en flujos de agentes que invocan funciones locales o APIs HTTP, con el servidor OpenAI como punto de entrada.
- Asistente de texto para tareas de interfaz: el modelo base esta orientado a GUI, por lo que puede usarse para asistir en la generacion de comandos, explicaciones de pantalla o acciones secuenciales descritas en lenguaje natural dentro de una aplicacion de escritorio.
- Despliegue en entornos con restricciones de consumo energetico: una P150 con 60,2 W en el perfil de servidor y 1,169 J/token permite operar el modelo en ubicaciones donde CUDA y alta potencia no son viables.
- Servicio interno de chat o completado en empresas que no pueden usar GPUs NVIDIA por politica de proveedor, aprovechando la licencia MIT para uso comercial.
- Banco de pruebas de cuantizacion bfp8: comparar la precision del formato bfp8 frente a los pesos originales del modelo base usando las metricas de divergencia KL y exactitud de respuesta que el autor publica en el repositorio Tensix.

## Benchmarks y rendimiento

Rendimiento del servidor medido en QuietBox 2 (4 tarjetas Blackhole p300c, 180 W TDP, ttnn 0.83.0), ISL 512, OSL 128, un usuario:

| Perfil | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | Energia (J/token) | Notas |
|---|---:|---:|---:|---:|---:|---|
| p150 | 172,4 | 2.969,2 | 49,71 | 60,2 | 1,169 | 1 chip bfp8 (d4096: 48,81 tok/s) |
| p300 | 105,1 | 4.869,6 | 76,34 | 119,1 | 1,477 | 2 chips bfp8 (d4096: 72,25 tok/s) |
| p300x2 | 102,5 | 4.996,9 | 111,17 | 220,0 | 1,782 | 4 chips bfp8 (d4096: 109,62 tok/s) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor remite al repositorio Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix para divergencia KL y exactitud de respuesta frente al modelo original.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole, en configuracion P150 (1 chip, 60,2 W en carga) o p300/p300x2 (2 y 4 chips respectivamente en QuietBox 2).
- Memoria de pesos: 9,10 GB en bfp8, mas el espacio de compilacion de kernels en `.tt-cache` por cada longitud de prompt.
- Software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (aprovisionado por `install.sh`), tt-model-manager y tensix-runner/tensix-kernels con commits fijados.
- No cabe en GPU de consumo: el despliegue no usa CUDA ni soporta RTX 4090, A100 o H100 con este paquete; para esos aceleradores debe usarse el modelo base microsoft/Sico-GUI-4B con vLLM u otro servidor compatible.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check` y `tt-model stop`. El servidor HTTP es compatible OpenAI con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput: TTFT de 102,5 a 172,4 ms y generacion de 49,71 a 111,17 tokens/s segun el perfil, con el primer arranque penalizado por la compilacion TT-NN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acelerador | Potencia | Throughput (tg) | Licencia |
|---|---|---|---:|---:|---:|---|
| Xylolabs/Sico-GUI-4B-tt-model (p150) | 4B | 4.224 | Blackhole P150 | 60,2 W | 49,71 tok/s | MIT |
| Xylolabs/Sico-GUI-4B-tt-model (p300x2) | 4B | 4.224 | 4x Blackhole | 220,0 W | 111,17 tok/s | MIT |
| microsoft/Sico-GUI-4B (base) | 4B | no disponible en esta ficha | GPU CUDA / CPU | no disponible | no disponible | MIT |
| Qwen3-4B (modelo de la misma familia) | 4B | no disponible en esta ficha | GPU CUDA / CPU | no disponible | no disponible | no disponible |

No hay datos de benchmarks comparativos publicados para establecer una comparacion de calidad frente a otros modelos de 4B; la comparativa disponible es exclusivamente de rendimiento por perfil de hardware.

## Limitaciones y advertencias

- Solo texto: el nombre del modelo base sugiere capacidades de interfaz grafica, pero este bundle sirve exclusivamente el modelo de texto, sin vision ni entrada de imagen.
- Concurrencia limitada a una peticion (`max_num_seqs = 1`), lo que lo hace inadecuado para servicios multiusuario sin replicar instancias.
- Contexto efectivo de 4.224 tokens, inferior al de otros modelos de la familia; conviene trocear prompts largos.
- Primer arranque lento por compilacion de kernels TT-NN por longitud de prompt; los cambios de longitud pueden provocar recompilaciones.
- El paquete esta vinculado a versiones concretas de ttnn (0.83.0), SFPI (7.96.0) y commits de tensix-runner/tensix-kernels; actualizaciones del stack pueden romper la reproducibilidad.
- Requiere Linux x86_64 y drivers TT-KMD >= 2.11; no hay soporte documentado para otros sistemas operativos o arquitecturas.
- Riesgo de alucinacion y sesgos del modelo base no cuantificado en la informacion disponible.
- Licencia MIT en pesos y Apache-2.0 en los scripts: uso comercial permitido, pero se debe conservar el aviso de copyright de Jiyong Youn y Xylolabs Inc., y no usar las marcas de Tenstorrent de forma que sugiera afiliacion.
- Proyecto comunitario independiente: no esta respaldado ni patrocinado por Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de redactar esta ficha: soporte y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-tt-model
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Pesos Tenstorrent: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
