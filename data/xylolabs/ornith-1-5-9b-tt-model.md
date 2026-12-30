# Xylolabs/Ornith-1.5-9B-tt-model

## Resumen
Ornith-1.5-9B-tt-model es un paquete de despliegue listo para ejecutar el modelo base ornith-ai/Ornith-1.5-9B sobre aceleradores Tenstorrent Blackhole (concretamente la configuracion P150 de un solo chip y configuraciones multichip p300 y p300x2). Lo publica Xylolabs y combina scripts de instalacion, un servidor HTTP compatible con la API de OpenAI y pesos cuantizados en formato bfp4-packed de 9,65 GB alojados en el repositorio Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix (revision b0c2a7070b5e, carpeta bfp4-packed/).

El problema que resuelve es la puesta en marcha de inferencia de un transformer de 9B de parametros fuera del ecosistema GPU habitual: el bundle se apoya en tt-model-manager, tensix-runner y tensix-kernels sobre ttnn 0.83.0, y expone un endpoint de generacion de texto y de tool calling sin necesidad de escribir codigo de bajo nivel. Es relevante ahora porque amplia la disponibilidad de modelos de 9B en hardware Blackhole con metricas de rendimiento publicadas y una licencia MIT permisiva.

La ficha describe el bundle tal y como aparece en Hugging Face; los datos sobre arquitectura interna, dataset de entrenamiento y benchmarks del modelo base no estan publicados en esta model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base ornith-ai/Ornith-1.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (segun el identificador del modelo base; numero exacto no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto en el servidor de inferencia (tamano de contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | bfp4-packed (formato BFP4 propio de la pila Tenstorrent/Xylolabs, 9,65 GB en pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, LICENSE-MODEL); scripts y servidor del bundle bajo Apache-2.0 |
| Formato de pesos | bfp4-packed alojado en Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix; no se distribuyen safetensors ni GGUF en este repositorio |

Requisitos de plataforma adicionales: Linux x86_64, un chip Tenstorrent Blackhole (32 GB de GDDR6) o configuraciones multichip, TT-KMD >= 2.11, SFPI 7.96.0 aprovisionado por install.sh y ttnn 0.83.0.

## Arquitectura y entrenamiento
El modelo base es ornith-ai/Ornith-1.5-9B, un transformer de generacion de texto finetuneado del que esta ficha no aporta informacion sobre numero de capas, dimensiones ocultas, mecanismo de atencion, volumen de tokens de entrenamiento ni tecnicas de alineacion como RLHF o DPO. Todo ello debe consultarse en la model card del modelo base.

La contribucion de Xylolabs es la capa de ejecucion: un bundle con install.sh, tensix-runner y tensix-kernels (commits fijados en el propio script de instalacion) que compila kernels TT-NN por longitud de prompt en el directorio .tt-cache, sirve las peticiones mediante un servidor HTTP compatible con OpenAI y gestiona el ciclo de vida con tt-model-manager. Los pesos se cargan en formato bfp4-packed (aproximadamente 4 bits por peso empaquetados, 9,65 GB), lo que reduce la huella de memoria frente a un checkpoint de 9B en 16 bits. El modo de razonamiento del modelo, identificado en la documentacion como etiquetas think, esta desactivado por defecto y se habilita con el parametro chat_template_kwargs.enable_thinking a true en la peticion.

## Capacidades
- Generacion de texto en modo chat mediante API HTTP compatible con OpenAI (endpoint de chat completions).
- Tool calling y function calling: el bundle incluye un comando de verificacion tt-model check --tools y, segun el changelog del 30 de diciembre de 2026, las llamadas a herramientas conservan los tipos de los argumentos.
- Razonamiento opcional en modo thinking, activable por peticion con enable_thinking a true.
- Streaming de respuestas por defecto, con gestion correcta de listas en el flujo y ocultacion de cadenas de parada segun el ultimo changelog.
- Ejecucion en un solo usuario concurrente (max_num_seqs a 1) con contexto por defecto de 4.224 tokens.
- Soporte multilingue no declarado en la model card.
- No se declaran capacidades de vision, audio, codigo como tarea especifica ni agentes multistep mas alla del tool calling expuesto por la API.

## Casos de uso
- Servicio de generacion de texto en entornos sin GPU NVIDIA o AMD: el bundle expone un servidor compatible con OpenAI sobre un Blackhole P150, de modo que aplicaciones existentes que hablan con un endpoint de chat completions pueden apuntar a tt-model serve sin cambios de codigo.
- Asistentes conversacionales de baja concurrencia en borde o laboratorio: con max_num_seqs a 1 y 4.224 tokens de contexto, es adecuado para asistentes de un solo usuario en estaciones de trabajo con tarjeta Blackhole, donde 77,7 W (1.246 J/token) suponen un consumo contenido.
- Orquestacion basada en herramientas: el soporte nativo de tool calling con conservacion de tipos de argumentos permite conectar el modelo a APIs externas para tareas como consulta de bases de datos, recuperacion de informacion o ejecucion de comandos, con verificacion previa mediante tt-model check --tools.
- Evaluacion y prototipado de modelos de 9B en hardware Tenstorrent: investigadores que necesiten comparar rendimiento en Blackhole frente a GPU pueden usar los perfiles p150, p300 y p300x2 con metricas de TTFT, throughput (58,05, 77,74 y 119,62 tokens/s) y consumo publicadas.
- Bases de conocimiento internas con respuestas de razonamiento moderado: activando enable_thinking por peticion se pueden generar respuestas con trazas de razonamiento para consultas complejas, manteniendo el modo rapido por defecto en el resto del trafico.
- Integracion en pipelines de agentes de codigo: el modelo card propone un prompt de arranque para agentes de codigo que ejecutan tt-model pull y tt-model serve, lo que facilita la configuracion automatizada de entornos de desarrollo con hardware Tenstorrent.
- Despliegue multichip en nexo de computo con varios Blackhole: los perfiles p300 (2 chips) y p300x2 (4 chips) escalan el throughput hasta 119,62 tokens/s con un TTFT de 92,2 ms, utiles cuando un solo chip no alcanza la tasa exigida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican metricas de rendimiento del servidor medidas en Blackhole p300c (TT-QuietBox 2), perfil de 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0 y telemetria hwmon a 4 Hz:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prompt processing (tok/s) | Generacion (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 170,7 | 2.999,1 | 58,05 | 77,7 | 1,246 | 1 chip, bfp4-packed (d4096: 55,41 tok/s) |
| p300 | 512 | 128 | 1 | 175,3 | 2.920,0 | 77,74 | 131,7 | 1,485 | 2 chips, bfp4-packed (d4096: 77,68 tok/s) |
| p300x2 | 512 | 128 | 1 | 92,2 | 5.554,3 | 119,62 | 236,2 | 1,807 | 4 chips, bfp4-packed (d4096: 118,19 tok/s) |

## Requisitos de hardware
- Inferencia: exclusivamente sobre Tenstorrent Blackhole con 32 GB de GDDR6 por chip; no se contempla ejecucion en GPU convencional con este bundle.
- Memoria de pesos: 9,65 GB en bfp4-packed, lo que deja margen amplio sobre los 32 GB del chip para cache de ejecucion y buffers de contexto de 4.224 tokens.
- Configuraciones soportadas: P150 de 1 chip, p300 de 2 chips y p300x2 de 4 chips; segun los perfiles medidos, el throughput pasa de 58,05 a 119,62 tokens/s al cuadruplicar los chips.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (provisto por install.sh) y tt-model-manager.
- Cabe en GPU de consumo: no, el bundle esta restringido a aceleradores Tenstorrent Blackhole.
- Opciones de despliegue: tt-model pull/serve/stop/check, servidor HTTP compatible con OpenAI, API compatible con vLLM segun las etiquetas del repositorio. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT entre 92,2 y 175,3 ms para ISL 512 y OSL 128 con un solo usuario; generacion de 58,05 a 119,62 tokens/s y prompt processing de 2.920 a 5.554 tokens/s segun el numero de chips. La primera ejecucion compila kernels por longitud de prompt en .tt-cache, lo que anade latencia de arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disposicion |
|---|---|---:|---|---|---|
| Xylolabs/Ornith-1.5-9B-tt-model | 9B (bfp4 de 9,65 GB) | 4.224 tokens en servidor | MIT (pesos), Apache-2.0 (bundle) | Blackhole P150, p300, p300x2 | Disponible en Hugging Face |
| ornith-ai/Ornith-1.5-9B | 9B | No disponible | No disponible en esta ficha | GPU generica | Disponible como modelo base |
| Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix | 9B (bfp4-packed) | No disponible | MIT (LICENSE-MODEL) | Blackhole | Disponible como repositorio de pesos |
| Otros bundles de 9B para Tenstorrent | No disponible | No disponible | No disponible | Blackhole | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento en benchmarks de calidad para comparar con alternativas de la misma categoria; la unica comparativa objetiva disponible es la tabla de rendimiento por configuracion de chips frente a la misma carga.

## Limitaciones y advertencias
- La ventana de contexto efectiva del servidor es de 4.224 tokens por defecto; las peticiones mas largas no estan soportadas por la configuracion entregada, aunque el modelo base podria admitir mas.
- Concurrencia limitada a un usuario (max_num_seqs a 1); no es adecuado para cargas de produccion con peticiones simultaneas sin adaptar el servidor.
- El modelo base no documenta en esta ficha idiomas soportados, datos de entrenamiento ni sesgos conocidos; el riesgo de alucinacion no esta cuantificado.
- El primer arranque compila kernels TT-NN por longitud de prompt, lo que puede provocar latencias elevadas y consumo temporal de disco en .tt-cache.
- Requiere hardware Tenstorrent Blackhole y TT-KMD >= 2.11; no es portable a GPU o CPU sin reimplementar el backend.
- Las etiquetas del repositorio mencionan vllm, pero el procedimiento documentado usa tt-model-manager y tensix-runner; no se detalla una ruta de despliegue con vLLM estandar.
- El bundle no esta afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas registradas de Tenstorrent.
- Los scripts del bundle (Apache-2.0) tienen un regime de licencia distinto al de los pesos (MIT); hay que revisar ambas condiciones para uso comercial.
- El changelog del 30 de diciembre de 2026 indica correcciones recientes en manejo de tool calls y streaming; conviene actualizar el paquete para evitar los problemas corregidos.
- No hay garantia de calidad ni datos de benchmarks publicados; cualquier uso en produccion debe acompanarse de evaluacion propia sobre el dominio objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Pesos en formato bfp4-packed: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos graficos y base del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
