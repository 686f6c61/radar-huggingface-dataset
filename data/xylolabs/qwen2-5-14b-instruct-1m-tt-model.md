# Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model

## Resumen

Qwen2.5-14B-Instruct-1M-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen/Qwen2.5-14B-Instruct-1M sobre hardware Tenstorrent Blackhole, concretamente en un chip P150. No es un modelo entrenado desde cero: es una integración de inferencia (bundle) con scripts, manifiesto y kernels que carga los pesos cuantizados en formato bfp4-packed y expone un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente, Qwen2.5-14B-Instruct-1M, es un transformer denso de 14.000 millones de parámetros con una ventana de contexto de 1 millón de tokens, orientado a generación de texto e instrucciones. Esta variante resulta relevante porque demuestra la ejecución de un modelo de ese tamaño en aceleradores Blackhole mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, con pesos de 13,76 GB y soporte de tool calling.

El paquete se distribuye bajo licencia Apache-2.0 y está pensado para usuarios con Linux x86_64, chip Blackhole P150, TT-KMD 2.11 o superior y la herramienta tt-model. La ficha no incluye datos de entrenamiento ni benchmarks de calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct-1M), ejecutado con tensix-runner y tensix-kernels sobre ttnn 0.83.0 |
| Parametros totales | 14.000 millones (según el modelo base Qwen2.5-14B-Instruct-1M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1 millón de tokens en el modelo base; el servidor del bundle limita max_model_len a 4.224 tokens |
| Tipos de cuantizacion | bfp4-packed (formato propio del bundle, 13,76 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4-packed, cargados desde Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix (commit af368a88c74d) |

## Arquitectura y entrenamiento

El componente distribuido en este repositorio es un bundle de despliegue, no un entrenamiento nuevo. El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14.000 millones de parámetros con contexto de 1 millón de tokens. Sobre él, Xylolabs aplica una cuantización bfp4-packed y lo ejecuta en el chip Blackhole P150 mediante tensix-runner y tensix-kernels, con las versiones fijadas en install.sh y sobre ttnn 0.83.0. El servidor HTTP resultante es compatible con la API de OpenAI.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada. El bundle sí incluye una gestión de caché de kernels TT-NN (.tt-cache) que compila kernels por longitud de prompt en el primer arranque, y una actualización del 27 de diciembre de 2026 que devuelve los resultados de herramientas en el formato propio del modelo y conserva las etiquetas think en las respuestas.

## Capacidades

- Generación de texto e instrucciones en el marco del modelo base Qwen2.5-14B-Instruct-1M.
- Soporte de tool calling y function calling, verificado mediante el comando `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI, lo que permite integrarlo como endpoint estándar.
- Modo de razonamiento con etiquetas think conservadas en las respuestas, según el changelog.
- Gestión de errores claros para peticiones mal formadas y devolución de resultados de herramientas en el formato del modelo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: permite servir Qwen2.5-14B-Instruct-1M en un chip P150 sin GPU convencional, usando `tt-model pull` y `tt-model serve` sobre el puerto 20000.
- Evaluación de cuantización bfp4: útil para medir la degradación de calidad frente al modelo en bf16 o fp16 en un chip especializado, con KL divergence y answer-check disponibles en el repositorio de pesos.
- Integración en pipelines con API de OpenAI: al exponer un servidor compatible, puede conectarse a clientes existentes que esperan el formato OpenAI sin adaptadores propios.
- Experimentación con tool calling en entornos de un solo usuario: el repositorio incluye `tt-model check --tools` para validar llamadas a herramientas antes de montar flujos de agentes.
- Prototipado en entornos de investigación con Blackhole: útil para desarrolladores que quieren probar el stack tensix-runner y tensix-kernels sin construir sus propios kernels.
- Punto de partida para despliegues escalados a dos chips: el perfil p300 muestra mayores tasas de generación (36,61 tok/s frente a 27,75 tok/s en p150), lo que permite planificar arquitecturas de 2 chips cuando se necesita más throughput.
- Pruebas de rendimiento y perfilado energético: el bundle reporta vatios y julios por token (78,1 W y 2,749 J/token en p150), útiles para estudios de eficiencia.

## Benchmarks y rendimiento

La información disponible no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Sí se publican métricas de inferencia del bundle:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 236,5 | 2.164,6 | 27,75 | 78,1 | 2,749 | 1 chip bfp4-packed (d4096: 25,73) |
| p300 | 512 | 128 | 1 | 297,2 | 1.722,5 | 36,61 | - | - | 2 chips bfp4-packed (d4096: 33,21) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Para KL divergence y answer-check accuracy se remite al repositorio de pesos Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole P150 (perfil p150) o 2 chips en perfil p300.
- Sistema: Linux x86_64 con TT-KMD 2.11 o superior.
- Herramientas: tt-model (tenstorrent/tt-model-manager); el bundle instala SFPI 7.96.0 en el entorno virtual si es necesario.
- Pesos: 13,76 GB en formato bfp4-packed.
- Proveedor de referencia: QuietBox 2 con 4x Blackhole p300c y 180 W TDP.
- No se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090); la información disponible solo documenta ejecución en Blackhole.
- Latencia y throughput: TTFT de 236,5 ms y 27,75 tok/s en p150; TTFT de 297,2 ms y 36,61 tok/s en p300, con ISL 512 y OSL 128 para un usuario.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI; el README menciona vllm como tag y un servidor HTTP compatible OpenAI gestionado por tt-model.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Qwen2.5-14B-Instruct-1M-tt-model (Xylolabs) | 14B | 1M en el base; 4.224 en el servidor | Apache-2.0 | Bundle para Blackhole P150 |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M | Apache-2.0 | Pesos estándar en Hugging Face |
| Qwen2.5-14B-Instruct | 14B | 32.768 (modelo original de la familia) | Apache-2.0 | Pesos estándar en Hugging Face |

No se dispone de datos de rendimiento comparativo frente a otros modelos en la información proporcionada. La única diferencia documentada con el modelo base es el límite de 4.224 tokens impuesto por el servidor del bundle y la cuantización bfp4-packed.

## Limitaciones y advertencias

- El servidor es de petición única: max_num_seqs = 1, por lo que no soporta concurrencia real.
- La longitud máxima del servidor es 4.224 tokens, muy inferior al contexto de 1 millón del modelo base.
- El arranque inicial compila kernels TT-NN por longitud de prompt en .tt-cache, lo que añade latencia la primera vez.
- Requiere hardware específico: Blackhole P150, TT-KMD 2.11 o superior y Linux x86_64; no se indica compatibilidad con GPUs convencionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario.
- No se proporcionan datos sobre sesgos, riesgos de alucinación ni idiomas; se aplican los del modelo base Qwen2.5-14B-Instruct-1M.
- La cuantización bfp4-packed puede degradar ligeramente la calidad respecto al modelo base; el propio README remite a un repositorio de pesos con KL divergence y answer-check.
- Licencia Apache-2.0 para scripts y manifiesto, con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos siguen la licencia del modelo base (apache-2.0).
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- Los tags incluyen vllm, pero la documentación describe el servidor de tt-model; conviene verificar el flujo real de despliegue antes de asumir integración con vLLM.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model
- Pesos: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model (gestor): https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos del README): https://github.com/XylolabsInc/tensix-bfp-gptq
