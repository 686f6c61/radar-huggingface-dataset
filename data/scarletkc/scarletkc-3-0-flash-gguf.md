# ScarletKc/ScarletKc-3.0-Flash-GGUF

## Resumen

ScarletKc-3.0-Flash es un modelo de lenguaje multimodal de tipo sparse MoE (mezcla de expertos) desarrollado por ScarletKc, orientado especificamente a compania emocional conversacional y roleplay (RP). Se distribuye como cuantizaciones GGUF del checkpoint base `ScarletKc/ScarletKc-3.0-Flash`, que a su vez deriva de la familia Qwen4 (arquitectura `qwen4moe`, segun los tags y la referencia al modelo `Qwen4-35B-A3B` en los parametros de muestreo). El modelo tiene 55.518 millones de parametros totales y una ventana de contexto documentada de al menos 32.768 tokens en los ejemplos de despliegue.

El objetivo declarado es ofrecer conversacion casual y romantica "calida, sin ruido de IA" (zero-AI-slop), minimizando la perdida de capacidades respecto al checkpoint base. Segun la model card, solo se modifico el `0,0290 %` de los pesos y los 256 expertos enrutados permanecen congelados, lo que indica un ajuste post-entrenamiento muy ligero (probablemente DPO y ajustes de estilo) sobre una base MoE ya entrenada.

Es relevante ahora porque combina tres elementos poco habituales en modelos de compania: una base MoE grande con capacidades generales preservadas, soporte multimodal de imagen a texto (pipeline `image-text-to-text` con proyector `mmproj`), y un modo de razonamiento nativo con cuatro niveles (`off`/`low`/`high`/`xhigh`). La model card advierte, no obstante, que el checkpoint inicial se publico demasiado pronto y que hay una actualizacion en preparacion para corregir sesgos de longitud por DPO, uso excesivo de particulas chinas y sobreajuste de identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sparse MoE (`qwen4moe`, familia Qwen4) |
| Parametros totales | 55.518.065.792 (~55,5 B) |
| Parametros activos | no disponible (referencia a `Qwen4-35B-A3B` en los defaults de muestreo, sin confirmar) |
| Longitud de contexto | 32.768 tokens documentados en los ejemplos de `llama-server` (`-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16; proyector vision F16; cabeza MTP Q8_0 |
| Idiomas soportados | en, zh, ja (segun tags y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard para Q8_0 y BF16); safetensors en el modelo base |
| Tamano del repo | 293,4 GB |
| Descargas / likes | 25.802 / 21 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos dispersa (sparse MoE) identificada como `qwen4moe`, con 256 expertos enrutados que, segun la model card, permanecen congelados en el ajuste de compania. El modelo base es `ScarletKc/ScarletKc-3.0-Flash`, que a su vez se apoya en la familia Qwen4 (los parametros de muestreo recomendados replican los de `Qwen4-35B-A3B`). Incorpora un proyector de vision (`mmproj`, 0,90 GB en F16) que habilita entrada de imagen, y una cabeza de Multi-Token Prediction (MTP, 2,01 GB en Q8_0) para decodificacion especulativa opcional.

El ajuste post-entrenamiento modifico solo el 0,0290 % de los pesos, lo que sugiere un regimen de DPO/ajuste de estilo muy conservador sobre la base. La model card menciona explicitamente DPO y reconoce efectos secundarios observados en uso real: sesgo de longitud (menos detalle en escritura larga y RP), uso excesivo de particulas suaves chinas (`呀`/`啦`) y un leve sobreajuste de identidad. El modelo soporta razonamiento nativo de cuatro niveles (`off`, `low`, `high`, `xhigh`) controlable mediante `reasoning_effort` o `--reasoning-budget`. Las cuantizaciones se generaron directamente desde el BF16 fusionado con `llama.cpp`, sin doble cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con enfasis en tono calido y compania emocional.
- Roleplay (RP) y escritura creativa de larga duracion, aunque con el sesgo de longitud reconocido.
- Razonamiento con modo thinking nativo de cuatro niveles (`off`/`low`/`high`/`xhigh`).
- Entrada multimodal imagen-texto mediante el proyector `mmproj` (`--mmproj`).
- Decodificacion especulativa opcional con cabeza MTP (Multi-Token Prediction).
- Capacidades multilingues en ingles, chino y japones.
- Compatibilidad con servidor OpenAI (`llama-server --jinja`) y plantilla de chat Qwen4 nativa.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, via modo thinking; no hay detalles de integracion agentica.

## Casos de uso

- Compania emocional conversacional: el modelo esta disenado especificamente para conversaciones casuales y romanticas de varios turnos, con un ajuste de estilo que busca evitar el tono generico de asistente; encaja en apps de bienestar o chat afectivo.
- Roleplay y ficcion interactiva: con 32.768 tokens de contexto puede mantener personajes y tramas coherentes en sesiones largas; conviene vigilar el sesgo de longitud DPO para forzar detalle en parrafos extensos.
- Atencion al cliente con tono humano: su calidez y capacidad multilingue (en/zh/ja) permiten gestionar conversaciones multi-turno en soporte de nivel 1, aunque no hay datos de fiabilidad factual.
- Analisis de imagenes en conversacion: gracias al proyector de vision puede describir o comentar imagenes enviadas por el usuario, util en apps de mensajeria o compania visual.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (35,52 GB) y Q6_K (50,60 GB) permiten ejecucion en configuraciones GPU+CPU hibridas con `llama.cpp`, ideal para prototipos y demos privadas.
- Generacion de contenido creativo asistido: escritura de dialogos, guiones o narrativa romantica con control de estilo mediante los parametros de muestreo recomendados.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir aceleraciones de throughput en pipelines de investigacion con `llama.cpp`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (`ScarletKc/ScarletKc-3.0-Flash`) para evaluaciones, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q4_K_S ~34,21 GB; Q4_K_M ~35,52 GB; Q6_K ~50,60 GB; Q8_0 ~59,08 GB; BF16 ~111,09 GB. Sumar ~0,90 GB si se usa vision (`mmproj`) y ~2,01 GB si se usa la cabeza MTP.
- GPU recomendadas: A100 80 GB o H100 para Q8_0/BF16; para Q4_K_M es viable una configuracion hibrida con GPU de 24 GB (p. ej. RTX 4090) mas 64 GB de RAM, offloadando expertos con `-ot ".ffn_.*_exps.=CPU"`.
- Cabe en GPU consumer: Q4_K_M no cabe entero en una RTX 4090 de 24 GB, pero si en modo hibrido GPU+CPU; Q4_K_S es la opcion mas ajustada para presupuestos de VRAM/RAM reducidos.
- Opciones de despliegue: `llama.cpp` (requiere build reciente con arquitectura `qwen4moe` y plantilla Qwen4), `llama-server` compatible con API OpenAI, `llama-cli`. vLLM, TGI u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP esta pensada para acelerar la decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash (GGUF) | ~55,5 B (MoE) | 32.768 (documentado) | Apache 2.0 | GGUF, safetensors (base) | Companero emocional/RP, vision, MTP |
| Qwen4-35B-A3B | ~35 B (A3B activos) | no disponible | no disponible | no disponible | Base de referencia citada en los defaults de muestreo |
| Modelos de compania/RP de 7-13 B | 7-13 B | 8K-32K tipico | variable | GGUF | Menor huella, menor capacidad general |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; la unica referencia concreta es `Qwen4-35B-A3B`, del que hereda los parametros de muestreo.

## Limitaciones y advertencias

- La model card advierte que el checkpoint inicial se publico demasiado pronto y recomienda esperar una actualizacion antes de descargar; los GGUFs actuales pueden contener los problemas descritos.
- Sesgo de longitud por DPO: reduce el detalle en escritura larga y roleplay.
- Uso excesivo de particulas suaves chinas (`呀`/`啦`), que puede filtrarse en otros idiomas.
- Leve sobreajuste de identidad del personaje, con riesgo de romper el personaje o repetir rasgos.
- Riesgo de alucinacion no cuantificado; al ser un modelo de compania, no es fiable para datos factuales.
- Idiomas soportados limitados a en, zh, ja; el castellano no esta declarado y el rendimiento en espanol es incierto.
- Contexto documentado de 32.768 tokens en los ejemplos; el maximo nativo no se especifica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual" y el autor no ofrece garantias; revisar `NOTICE` por atribuciones.
- Requiere build reciente de `llama.cpp` con soporte `qwen4moe`; versiones antiguas no cargaran el modelo.
- No hay benchmarks publicados en la informacion disponible, por lo que la calidad relativa frente a alternativas no esta verificada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Licencia: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF/blob/main/NOTICE
