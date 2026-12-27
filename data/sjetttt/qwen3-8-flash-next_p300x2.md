# sjettTT/qwen3.8-flash-next_p300x2

## Resumen

`sjettTT/qwen3.8-flash-next_p300x2` es un paquete de despliegue derivado de Qwen3.8-Flash-Next (Qwen team), un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros totales con aproximadamente 6.000 millones activos por token. El paquete no redistribuye los pesos originales en formato estandar, sino que prepara el modelo para ejecutarse sobre dos chips Tenstorrent p300c (QuietBox 2) mediante un servidor HTTP propio compatible con la API de chat de OpenAI.

Su relevancia practica es que permite inferir un MoE de 125B en hardware acelerador no-GPU con una ventana de contexto de 131.008 tokens, decodificacion especulativa por prediccion multi-token (MTP) con tres borradores y soporte de entrada de texto e imagen. El paquete incluye perfiles de servicio para 1, 2 o 4 usuarios concurrentes, con limites de contexto de 131.008 o 65.472 tokens segun el perfil.

El modelo esta publicado bajo licencia `qwen-community-1.0` y se empaqueta con tt-model-manager 0.1.0 (esquema de manifiesto 5.1). El repositorio ocupa 1,0 GB, pero el despliegue real requiere descargar los pesos originales desde Hugging Face y unos 450 GB de disco libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; pesos densos en 8-bit block floating point y expertos enrutados en 4-bit block floating point |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones por token (6B) |
| Longitud de contexto | 131.008 tokens (perfiles `c128k` y `c128k-2users`); 65.472 tokens en `c64k-4users` |
| Tipos de cuantizacion | Block floating point: 4-bit para expertos enrutados, 8-bit para pesos densos |
| Idiomas soportados | No disponible en la model card |
| Licencia | qwen-community-1.0 (licencia "other" en HF) |
| Formato de pesos | Pesos base descargados desde Qwen/Qwen3.8-Flash-Next (commit f5d08274bafd880402bd16f5e3e6c514136ec06c); conversion de expertos realizada en el primer arranque; empaquetado con tt-model-manager 0.1.0, manifiesto 5.1 |

Datos adicionales de despliegue: hardware objetivo p300x2 (QuietBox 2, 2x p300c), servidor HTTP en el puerto 20000, `max_model_len` de 131.008 o 65.472 segun perfil, disco requerido ~450 GB (360 GB de pesos, 65 GB de expertos convertidos, 5 GB de imagen Docker y ~10 GB por tamano de contexto), y RAM anfitriona suficiente para mantener en cache de paginas la tabla de embeddings n-gram de 104 GB.

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 125B de parametros totales y ~6B activos por token. La model card original (no incluida en la informacion disponible) es la referencia para los datos de entrenamiento, composicion del dataset y metodos de alineacion; esta ficha no dispone de esos detalles.

La innovacion tecnica destacada en este paquete es el despliegue con decodificacion especulativa mediante prediccion multi-token (MTP) con tres borradores, que reduce el coste por token generado al aceptar varios tokens por paso. Para encajar en el hardware, los expertos enrutados se convierten en el primer arranque a block floating point de 4 bits y los pesos densos se ejecutan en block floating point de 8 bits. El primer arranque compila kernels para el dispositivo (varios minutos) y tarda 12 minutos adicionales en convertir expertos y construir caches; los arranques posteriores son mas rapidos. El servidor expone un agregado de rendimiento de 250-276 tok/s en un usuario y con cache de prompts, bajo a 52-97 tok/s con cuatro usuarios concurrentes segun el perfil.

## Capacidades

- Generacion de texto y razonamiento paso a paso (modo "thinking" activado por defecto, desactivable con `chat_template_kwargs.enable_thinking: false`).
- Comprension de imagen como entrada (pipeline `image-text-to-text`): imagenes enviadas como partes `image_url` con URLs `data:`; el texto es la unica salida.
- Llamada a herramientas en estilo OpenAI (`tools`, `tool_choice`), con el razonamiento emitido en el campo `reasoning_content`.
- API de chat compatible con OpenAI: `/v1/chat/completions` (con y sin streaming), `/v1/models` y `/health`, identificando el modelo como `"model": "Qwen/Qwen3.8-Flash-Next"`.
- Decodificacion especulativa integrada (MTP, tres borradores) para acelerar la generacion en los perfiles configurados.
- Atencion a conversaciones largas: hasta 131.008 tokens de entrada mas salida en los perfiles `c128k` y `c128k-2users`; 65.472 tokens en `c64k-4users`.
- Multiusuario concurrente: 1, 2 o 4 usuarios simultaneos segun el perfil, con decodificacion greedy obligatoria en los perfiles de 2 y 4 usuarios.
- Ajuste de muestreo configurable en el perfil `c128k`: thinking con `temperature 1.0, top_p 0.95, top_k 20`; no-thinking con `temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5`.
- Rechazo explicito (HTTP 400) de parametros no soportados: `response_format` distinto de `text`, `logit_bias`, `parallel_tool_calls: false` y prompts que excedan el contexto sumado a `max_tokens`.

## Casos de uso

- Asistente de codigo y analisis tecnico con contexto largo: en perfil `c128k` un usuario puede cargar repositorios completos o documentacion de hasta 131.008 tokens y obtener respuestas a ~230 tok/s en prompts cortos y ~143 tok/s con prompts de ~118k tokens (medido en ahorro de decodificacion).
- Atencion al cliente automatizada multiusuario: el perfil `c64k-4users` atiende cuatro conversaciones concurrentes con 65.472 tokens de contexto cada una; es adecuado para boxes que atienden picos de carga sin granja de GPU.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text acepta imagenes via `data:` URL para extraer informacion de capturas, formularios o diagramas y combinarla con texto en la misma conversacion.
- Pipelines de agentes con tool calling: el soporte de `tools`/`tool_choice` con razonamiento en `reasoning_content` permite encadenar llamadas a funciones (consultas a APIs, ejecucion de scripts) en un servidor compatible con OpenAI sin adaptadores propietarios.
- Evaluacion de razonamiento matematico en modo thinking: los datos propios del paquete muestran 97,1 % en GSM8K (1.281 de 1.319) con un usuario y decodificacion greedy, lo que respalda su uso en demos de razonamiento escolar o academico; el mismo conjunto con cuatro usuarios concurrentes obtiene 96,9 % (1.278 de 1.319).
- Prototipado en entornos sin GPU: es la opcion para equipos que disponen de un QuietBox 2 (2x p300c) y quieren servir un MoE de 125B en local sin depender de NVIDIA, con despliegue en un solo comando (`tt serve`).

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado | Condiciones |
|---|---|---|
| GSM8K (1.319 preguntas) | 97,1 % (1.281/1.319) | Un usuario, thinking desactivado, greedy; medido con el paquete p150x4, mismo codigo de modelo |
| GSM8K con 4 usuarios | 96,9 % (1.278/1.319) | Misma metodologia, concurrencia de 4 usuarios |
| Concordancia de siguiente token con el modelo original | 96,2 % | 8.416 posiciones, un usuario, drafting activado; medido en 4 chips p150 |

Rendimiento de servicio medido el 2026-12-26 en QuietBox 2 (2x p300c), respuestas greedy en streaming de hasta 500 tokens, thinking off, peticiones simultaneas (medianas de 2-4 peticiones):

| Perfil | Usuarios | Tokens de prompt | Time to first token (s) | Decode tok/s por usuario |
|---|---|---|---|---|
| `c128k` (por defecto) | 1 | 28 | 0,10 | 230 |
| `c128k` | 1 | 32.778 | 2,89 | 179 |
| `c128k` | 1 | 117.864 | 12,18 | 143 |
| `c128k-2users` | 2 | 28 | 1,73 | 198 |
| `c128k-2users` | 2 | 32.778 | 5,98 | 134 |
| `c128k-2users` | 2 | 117.864 | 20,21 | 106 |
| `c64k-4users` | 4 | 28 | 1,61 | 97 |
| `c64k-4users` | 4 | 32.778 | 8,58 | 52 |

Con muestreo (`temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5`) en el perfil `c128k` un usuario obtuvo 185 tok/s con prompts cortos. La velocidad de decodificacion depende de cuantos tokens borrador acepta el MTP, que varian con el texto generado.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2, es decir, un QuietBox 2 con dos chips p300c. No hay soporte para GPU ni CPU.
- Disco: aproximadamente 450 GB libres (360 GB de pesos, 65 GB de expertos convertidos, 5 GB de imagen Docker y ~10 GB por tamano de contexto utilizado).
- RAM anfitriona: suficiente para mantener en cache de paginas la tabla de embeddings n-gram de 104 GB; sin ella el rendimiento de servidor se degrada por acceso a disco.
- Software: CLI `tt` de Tenstorrent (`uv tool install tenstorrent`) o `tt-model` directamente, y Docker. Despliegue con `tt serve sjettTT/qwen3.8-flash-next_p300x2` o `tt-model serve ...`, expuesto en el puerto 20000.
- Arranque: compilacion de kernels en el primer arranque (varios minutos) y conversion de expertos mas construccion de caches (unos 12 minutos en la caja de pruebas).
- Latencia y throughput: tiempo hasta el primer token de 0,10 s (prompt de 28 tokens) a 12,18 s (prompt de 117.864 tokens) con un usuario; de 1,61 s a 20,21 s segun perfil y longitud en concurrencia. Decodificacion de 52 a 230 tok/s por usuario en funcion del perfil.
- Perfiles disponibles: `c128k` (1 usuario, 131.008 tokens, muestreo o greedy), `c128k-2users` (2 usuarios, 131.008 tokens, greedy) y `c64k-4users` (4 usuarios, 65.472 tokens, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sjettTT/qwen3.8-flash-next_p300x2 | 125B totales / ~6B activos | 131.008 tokens (65.472 en perfil de 4 usuarios) | GSM8K 97,1 %; 230 tok/s (1 usuario, prompt corto) | qwen-community-1.0 | Hugging Face, ejecucion sobre Tenstorrent p300x2 |
| sjettTT/qwen3.8-flash-next_p150x4 | 125B totales / ~6B activos (mismo modelo base) | No disponible en la informacion proporcionada (paquete para TT-QuietBox, 4x p150) | En este se midio el GSM8K del que se informa arriba | qwen-community-1.0 | Hugging Face, ejecucion sobre 4x p150 |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 125B totales / ~6B activos | No disponible en la informacion proporcionada | Referencia de concordancia del 96,2 % frente al paquete | qwen-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas con otros modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Con dos o cuatro usuarios, enviar el mismo prompt dos veces puede generar textos diferentes: en estos perfiles el muestreo se desactiva y el servidor rechaza solicitudes con parametros de muestreo.
- La decodificacion especulativa (MTP) acepta un numero variable de tokens borrador segun el texto, por lo que la velocidad no es constante y la concordancia con el modelo original es del 96,2 % en las posiciones medidas.
- El paquete no incluye los pesos: el primer arranque los descarga del repositorio Qwen/Qwen3.8-Flash-Next en un commit concreto, con lo que se depende de la disponibilidad de ese repositorio y de su license.
- Requiere hardware Tenstorrent p300x2; no es desplegable en GPU, CPU, vLLM, llama.cpp ni Ollama.
- Consumo de recursos elevado: ~450 GB de disco, RAM anfitriona para 104 GB de tabla de embeddings y ~12 minutos de preparacion en el primer arranque.
- Limites del servidor: solo URLs `data:` para imagenes (no descarga URLs remotas); se rechazan con HTTP 400 `response_format` distinto de `text`, `logit_bias`, `parallel_tool_calls: false` y prompts que sumen mas de la ventana de contexto con `max_tokens`.
- El modelo no emite salida de audio ni voz; el pipeline es image-text-to-text con salida de texto.
- Idiomas soportados no documentados en la model card del paquete; consultar la del modelo base antes de desplegar en entornos multilingues.
- La licencia qwen-community-1.0 ("other") puede imponer condiciones adicionales al uso comercial; revisar el enlace de la licencia del modelo base antes de explotarlo en produccion.
- Los benchmarks de GSM8K se midieron con el paquete p150x4 (mismo codigo de modelo) y la concordancia con el modelo original en cuatro chips p150 fuera del contenedor, no en la configuracion p300x2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjettTT/qwen3.8-flash-next_p300x2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Paquete alternativo para TT-QuietBox (4x p150): https://huggingface.co/sjettTT/qwen3.8-flash-next_p150x4
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
