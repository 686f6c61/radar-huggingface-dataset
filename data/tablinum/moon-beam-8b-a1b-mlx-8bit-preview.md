# tablinum/Moon-Beam-8B-A1B-MLX-8bit-Preview

## Resumen

Moon-Beam 1 · 8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por tablinum, con 8.000 millones de parametros totales y aproximadamente 1.000 millones activos por token. Esta ficha corresponde a la compilacion cuantizada a 8 bits en formato MLX, pensada para Macs con Apple Silicon, que ocupa 8,87 GB en disco y es la mas fiel al modelo completo de las dos variantes MLX publicadas.

El modelo esta disenado especificamente para responder a partir de pasajes recuperados de una biblioteca consultable (el denominado componente "engram" o biblioteca engram). Con la biblioteca abierta, Moon-Beam 1 respondio correctamente 601 de 1.000 preguntas de SimpleQA; con la biblioteca cerrada, solo 30. Esa dependencia del contexto recuperado es la caracteristica diferencial del modelo.

Su relevancia actual radica en que combina una ventana de contexto de 131.072 tokens con soporte de razonamiento en modo "thinking" activado por defecto y de llamadas a herramientas (tool calling), lo que lo hace apto para flujos de recuperacion aumentada (RAG) y agentes locales en hardware de consumo Apple. La licencia MIT facilita su uso comercial sin restricciones de atribucion mas alla de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con arquitectura hibrida `bailing_hybrid` |
| Parametros totales | 8B (segun la model card; recuento de parametros no verificado) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 8 bits (esta build); el modelo base tambien tiene builds GGUF (Q8_0, Q6_K, Q4_K_M) y MLX mixed-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 8,9 GB (8,87 GB segun la model card) |
| Modelo base | `tablinum/Moon-Beam-8B-A1B` (relacion: quantized) |
| Pipeline | text-generation |
| Entorno objetivo | Apple Silicon (Mac con chip Apple) |

## Arquitectura y entrenamiento

Moon-Beam 1 emplea una arquitectura de mezcla de expertos etiquetada como `bailing_hybrid`, con 8B de parametros totales y unos 1B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El modelo esta entrenado para responder a partir de pasajes que le entrega una biblioteca consultable (componente "engram"); no se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

Como innovacion destacable, el modelo incorpora un modo de razonamiento ("thinking") activado por defecto, que puede desactivarse mediante el parametro `enable_thinking: false` en la plantilla de chat. Ademas, la build MLX 8-bit mantiene una fidelidad muy alta respecto a los pesos BF16 completos: elige el mismo siguiente token el 99,20% de las veces en chat, codigo y matematicas, y el 97,40% en WikiText.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento en modo "thinking" activado por defecto, desactivable por peticion o por comando.
- Soporte de llamadas a herramientas (tool calling), con integracion especifica para la biblioteca engram mediante `--library-tool`.
- Respuesta basada en recuperacion (RAG): entrenado para responder a partir de pasajes recuperados.
- Ventana de contexto larga de 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno.
- Capacidad de busqueda sobre una biblioteca local de tablas (EngramBench) y memoria a largo plazo a traves del proxy `terrabeam`.
- Compatible con servidor estilo OpenAI via `mlx_lm.server`.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.

## Casos de uso

- **Atencion al cliente automatizada:** el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el historial completo sin truncamientos agresivos.
- **Sistemas de preguntas y respuestas con recuperacion (RAG):** combinado con el proxy `terrabeam --library-tool`, recupera pasajes de una biblioteca local y los usa para responder; la mejora de 30 a 601 aciertos en SimpleQA ilustra el escenario para el que fue entrenado.
- **Asistentes de documentacion tecnica local:** con la biblioteca abierta, el modelo puede consultar tablas y referencias internas (86,5% en EngramBench) para responder consultas sobre APIs o configuraciones sin salir del Mac.
- **Agentes locales con tool calling:** el soporte de function calling permite encadenar herramientas (busqueda, calculo, consulta de tablas) en flujos multi-paso ejecutados integramente en Apple Silicon.
- **Prototipado e investigacion en Mac:** desarrolladores que trabajan en entornos Apple pueden ejecutar un MoE de 8B en 8,87 GB con `mlx-lm`, sin GPU dedicada, para experimentar con arquitecturas MoE y modo thinking.
- **Analisis de documentos largos con memoria:** usar `--memory long-term` en terrabeam permite mantener contexto persistente entre sesiones para tareas de seguimiento documental.
- **Generacion de codigo y matematicas en local:** el modelo conserva alta fidelidad respecto a BF16 (99,20% de coincidencia de siguiente token en chat, codigo y matematicas) y es adecuado para asistencia de programacion offline.
- **Evaluacion de modelos de recuperacion:** la biblioteca y el script `engram_eval.py` permiten reproducir evaluaciones de SimpleQA sobre Wikipedia en un entorno controlado.

## Benchmarks y rendimiento

| Test | Biblioteca cerrada | Biblioteca abierta |
|---|---|---|
| SimpleQA (1.000 preguntas) | 30 aciertos | 601 aciertos |
| EngramBench (503 preguntas) | 12,1% | 86,5% |
| AA-Omniscience (200 preguntas) | 10,5% | 28,0% |

Fidelidad de la cuantizacion frente a BF16 (coincidencia del siguiente token):

| Build | Chat, codigo y matematicas | WikiText | Tamano |
|---|---|---|---|
| MLX 8-bit (esta build) | 99,20% | 97,40% | 8,87 GB |
| Q8_0 | 99,18% | 97,20% | no disponible |
| Q6_K | 98,92% | 96,74% | no disponible |
| Q4_K_M | 97,65% | 92,74% | no disponible |
| MLX mixed-bit | 96,75% | 90,92% | 4,92 GB |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM/almacenamiento estimado:** 8,87 GB de pesos en disco para la build MLX 8-bit; en Mac con memoria unificada, debe reservarse al menos esa cantidad mas la memoria de la ventana KV (que crece con la longitud de contexto, hasta 131.072 tokens).
- **GPU recomendadas:** exclusivamente Apple Silicon (Macs con chip de la serie M). No esta pensada para GPU NVIDIA; para esas plataformas debe usarse la build GGUF o los pesos completos.
- **Cabe en hardware de consumo:** si, en Macs Apple Silicon; el repositorio de 8,9 GB encaja en equipos con al menos 16 GB de memoria unificada, aunque con contexto muy largo se recomienda 32 GB o mas.
- **Opciones de despliegue:** `mlx-lm` (version 0.32 o superior), `mlx_lm.generate` y `mlx_lm.server` (API estilo OpenAI); proxy `terrabeam` para anadir la biblioteca engram y memoria a largo plazo.
- **Latencia y throughput estimados:** no disponibles en la informacion proporcionada.
- **Configuracion recomendada de muestreo:** `--temp 1.0 --top-p 0.95 --top-k 20 --max-tokens 32768`; sin estos parametros mlx-lm usa decodificacion greedy, que puede provocar bucles de repeticion, y corta a 100 tokens en `generate` o 512 en `server`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Rendimiento relevante |
|---|---|---|---|---|---|---|
| Moon-Beam 8B-A1B MLX 8-bit | 8B | ~1B | 131.072 | MIT | MLX safetensors | Fidelidad 99,20% vs BF16; 601/1.000 en SimpleQA con biblioteca |
| Moon-Beam 8B-A1B MLX mixed-bit | 8B | ~1B | 131.072 | MIT | MLX safetensors | 4,92 GB; fidelidad 96,75%/90,92% |
| Moon-Beam 8B-A1B GGUF | 8B | ~1B | 131.072 | MIT | GGUF (Q8_0, Q6_K, Q4_K_M) | 99,18% vs BF16 con Q8_0 |
| Moon-Beam 8B-A1B pesos completos | 8B | ~1B | 131.072 | MIT | BF16 safetensors | Referencia de fidelidad |

No se dispone de modelos comparables de otros autores en la informacion proporcionada para establecer comparaciones cruzadas de rendimiento.

## Limitaciones y advertencias

- **Dependencia de la biblioteca:** el rendimiento cae drasticamente sin la biblioteca engram abierta (de 601 a 30 aciertos en SimpleQA); el modelo no es fiable para conocimiento factual sin contexto recuperado.
- **Solo ingles:** la metadata y la model card indican soporte exclusivo del ingles (`en`); no se garantiza buen comportamiento en otros idiomas.
- **Riesgo de alucinacion:** sin pasajes recuperados, el modelo tiende a responder con informacion incorrecta; incluso con biblioteca abierta, AA-Omniscience alcanza solo el 28,0%.
- **Decodificacion greedy peligrosa:** sin los parametros de muestreo recomendados puede entrar en bucles de repeticion; es responsabilidad del despliegue fijar `temp`, `top-p`, `top-k` y `max-tokens`.
- **Contexto truncado por defecto:** mlx-lm corta a 100 tokens en `generate` y 512 en `server` si no se ajusta `max-tokens`.
- **Restriccion de plataforma:** esta build MLX solo funciona en Apple Silicon; en otras plataformas debe usarse GGUF o pesos completos.
- **Recuento de parametros no verificado:** el alcance de los 8B y 1B activos procede de la model card y no ha sido verificado en el repositorio.
- **Licencia MIT:** permite uso comercial y modificaciones con la unica obligacion de conservar el aviso de derechos de autor; no impone restricciones adicionales, pero conviene revisar la licencia de los datos de la biblioteca engram descargada (6,6 GB por defecto, 33,6 GB con `--pack wiki`).
- **Estado preview:** el nombre del repositorio incluye "Preview", lo que sugiere que puede haber cambios en pesos o plantilla.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-8bit-Preview
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Pesos completos: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build MLX mixed-bit: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Biblioteca engram (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Resultados calificados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
