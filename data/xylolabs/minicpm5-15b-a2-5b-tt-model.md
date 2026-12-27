# Xylolabs/MiniCPM5-15B-A2.5B-tt-model

## Resumen

MiniCPM5-15B-A2.5B-tt-model es un paquete de despliegue publicado por Xylolabs que permite servir el modelo openbmb/MiniCPM5-15B-A2.5B en un chip Tenstorrent Blackhole de un solo die. No es un modelo entrenado desde cero, sino una exportación optimizada (formato bfp8) del MiniCPM5-15B-A2.5B junto con el código de lanzamiento necesario para ejecutarlo mediante tensix-runner y tensix-kernels.

El modelo base es un transformer de arquitectura MoE (mixture of experts) con 15.000 millones de parámetros totales y 2.500 millones de parámetros activos por token, orientado a generación de texto y con modo de razonamiento (thinking) activable opcionalmente. La versión de Xylolabs añade soporte de tool calling, servidor HTTP compatible con peticiones de chat y gestión del ciclo de vida mediante tt-model-manager.

Es relevante como ejemplo de inferencia de un MoE de 15B fuera de GPUs convencionales: el chip Blackhole de Tenstorrent actúa como acelerador dedicado, y todo el flujo (descarga de pesos, arranque del servidor, health check y consulta) queda encapsulado en los comandos `tt-model`. La licencia Apache-2.0 aplica tanto al código del bundle como a los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en openbmb/MiniCPM5-15B-A2.5B) |
| Parámetros totales | 15B |
| Parámetros activos | 2,5B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfp8 (formato de punto flotante en bloque para Tenstorrent) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Exportación bfp8 para Tenstorrent Tensix (cargada desde Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 15B parámetros totales con 2,5B activos por token, lo que reduce el coste de inferencia por paso respecto a un denso equivalente. El bundle de Xylolabs no modifica los pesos del modelo original; los exporta a bfp8 (un formato de punto flotante en bloque específico del ecosistema Tensix/SFPI de Tenstorrent) y los acompaña de un servidor de chat de un solo chip.

El runtime utiliza tensix-runner y tensix-kernels, con versiones fijadas en el `install.sh` (TT-NN 0.83.0 y SFPI 7.96.0). Las capas de expertos enrutados se cargan al arrancar el servidor, por lo que es necesario esperar a que `/health` responda antes de enviar la primera petición. No se proporcionan detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset o si hubo RLHF/DPO) en la información disponible.

Una peculiaridad funcional del despliegue es que el modo de razonamiento viene desactivado por defecto: se habilita por petición con `"chat_template_kwargs": {"enable_thinking": true}` (etiquetas think del template). El changelog del 27 de diciembre de 2026 incorpora tool calling en el formato propio del modelo, reconocimiento de llamadas a herramientas y errores explícitos para peticiones mal formadas.

## Capacidades

- Generación de texto en modo chat, con plantilla de chat propia del modelo.
- Modo de razonamiento opcional mediante el interruptor `enable_thinking` del template.
- Soporte de tool calling, con resultados de herramientas en el formato del modelo y detección de llamadas a herramientas (añadido en el changelog del 2026-12-27).
- Adecuado para razonamiento matemático básico (el ejemplo oficial comprueba `17 * 24`).
- Servidor HTTP completo (endpoint `/health`, puerto configurable) que lo hace consumible por clientes tipo OpenAI.
- Capacidades multilingües: no disponible (los idiomas del modelo base no se detallan en la información proporcionada).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- **Inferencia en hardware de bajo consumo dedicado**: servir un MoE de 15B en un único chip Blackhole de Tenstorrent, sin GPU. El bundle incluye instalación, descarga y arranque en tres comandos.
- **Agentes de código con tool calling**: el modelo puede ejecutar llamadas a herramientas estructuradas; el changelog del 27 de diciembre confirma el reconocimiento de tool calls y la devolución de resultados en formato compatible, lo que permite integrarlo como backend de agentes en entornos Linux x86-64.
- **Punto de servicio local en red interna**: el servidor escucha en un puerto local (por defecto 20000) y expone `/health`, adecuado para desplegar un chat de equipo detrás de un proxy corporativo sin depender de la nube.
- **Asistentes con razonamiento bajo demanda**: el modo `enable_thinking` se activa por petición, permitiendo usar el modelo en modo rápido por defecto y reservar el razonamiento explícito para consultas complejas.
- **Evaluación de despliegues MoE fuera de NVIDIA**: útil para equipos que investigan alternativas a H100/A100 con chips Tensix, comparando latencia, throughput y calidad con los mismos pesos exportados a bfp8.
- **Prototipado de recomendadores o clasificadores de textos**: el modelo base es de generación de texto, adecuado para resúmenes o reformulación y generación de informes cuando el contexto requerido no exceda la ventana del modelo (valor no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **Acelerador**: chip Tenstorrent Blackhole (un solo die); el paquete está marcado con los tags `blackhole` y `p150`.
- **CPU/SO**: Linux x86-64. `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- **VRAM**: no disponible; el modelo no se ejecuta en GPU, sino en la memoria del chip Tenstorrent. El formato bfp8 de los pesos permite distribuirlos en el chip, pero no se detalla el reparto entre memoria del host y del dispositivo.
- **GPU consumer**: no aplica; no se menciona soporte para CUDA/Rockchip/Apple.
- **Despliegue**: `tt-model` (tt-model-manager) con los subcomandos `pull`, `serve` y `check`. El servidor interno usa tensix-runner y tensix-kernels.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Licencia | Acelerador objetivo |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-tt-model (Xylolabs) | 15B / 2,5B | No disponible | Apache-2.0 | Tenstorrent Blackhole (bfp8) |
| openbmb/MiniCPM5-15B-A2.5B | 15B / 2,5B | No disponible | No disponible en esta ficha | GPU convencional |
| Modelos MoE comparables (p. ej. Qwen3 30B-A3B, DeepSeek 16B-A2.7B) | No disponible en la información | No disponible | No disponible | GPU |

No se dispone de datos de rendimiento del modelo de Xylolabs ni del original; la única diferencia verificable respecto a openbmb/MiniCPM5-15B-A2.5B es el formato de pesos (bfp8), el servidor y el runtime de Tenstorrent.

## Limitaciones y advertencias

- Solo funciona en hardware Tenstorrent Blackhole con Linux x86-64; no hay soporte CUDA ni para otras plataformas.
- Requiere instalar TT-NN 0.83.0 y SFPI 7.96.0 mediante `install.sh` con versiones fijadas de tensix-runner y tensix-kernels.
- Las capas de expertos enrutados se cargan al arrancar el servidor; hay que esperar a que `/health` responda antes de la primera petición, lo que puede provocar errores en arranques automatizados.
- El modo de razonamiento está desactivado por defecto; si no se envía `enable_thinking`, no se produce el razonamiento paso a paso.
- No se han publicado benchmarks: no hay evidencia pública de calidad frente a alternativas.
- No se especifica la longitud de contexto ni los idiomas soportados, ni sesgos o tasas de alucinación.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Blackhole y Tensix son propiedad de Tenstorrent.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base por si impone condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Exportación bfp8 para Tensix: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/tree/108be9d5bd69bbae77579dc89aae896cb739ea3e/bfp8
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
