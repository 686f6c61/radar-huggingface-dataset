# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen
Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-SafeRL de Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Blackhole, entre otras) mediante tiles en formato block-floating-point (`bfloat4_b` y `bfloat8_b`). El modelo resuelve un problema muy concreto: permitir desplegar un LLM de 4.000 millones de parametros con alineacion de seguridad reforzada sobre hardware Tenstorrent, sin depender exclusivamente de GPUs NVIDIA o AMD y manteniendo tasas de generacion medibles en chips Blackhole p300c.

El modelo base Qwen3-4B-SafeRL es una version de Qwen3-4B entrenada con aprendizaje por refuerzo usando una recompensa hibrida que combina seguridad (Qwen3Guard-Gen-4B), utilidad (WorldPM-HelpSteer2) y penalizacion de rechazos innecesarios. Esto permite mantener garantias de seguridad sin caer en respuestas evasivas. La cuantizacion BFP4/BFP8 reduce el tamano del repositorio a 7,5 GB, con KL medio frente a BF16 de 0,067 (BFP4) y 0,0011 (BFP8) sobre 16.240 posiciones en ingles y coreano.

Su relevancia actual radica en ser uno de los pocos modelos publicados especificamente troceados en tiles Tensix para `tt-metal`/`ttnn`, con benchmarks reproducibles de latencia, throughput y consumo en Blackhole (1, 2 y 4 chips), lo que facilita evaluar el coste energetico real (J/token) frente a soluciones GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (4B) cuantizado en tiles Tensix BFP; no disponible mas detalle de capas |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base se denomina Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-SafeRL, un transformer denso de la familia Qwen3 con aproximadamente 4.000 millones de parametros. El ajuste de seguridad se realizo mediante aprendizaje por refuerzo con una recompensa hibrida que combina tres terminos: maximizacion de seguridad evaluada por Qwen3Guard-Gen-4B, maximizacion de utilidad evaluada por WorldPM-HelpSteer2, y minimizacion de rechazos innecesarios tambien puntuada por Qwen3Guard-Gen-4B. Este diseno busca mantener el comportamiento de rechazo ante promptings adversariales sin caer en la sobre-rechazo de solicitudes benignas.

Sobre esa base, Xylolabs aplica una cuantizacion block-floating-point (BFP) orientada a Tensix. Las matrices del decodificador se representan en `bfloat4_b` o `bfloat8_b` en funcion del paquete elegido, y el resto de tensores permanecen en BF16. Cada formato se almacena en un directorio independiente (`bfp4-packed/`, `bfp8-packed/`) con tiles empaquetados para su carga directa con `tensix-runner`. La fidelidad numerica se documenta con KL medio a BF16 de 0,067216 (BFP4) y 0,001148 (BFP8) sobre 16.240 posiciones en ingles y coreano, y con coincidencia greedy de 32/32 en BFP8 (multi-chip) y 31+1/32 en BFP4 frente a Transformers.

## Capacidades
- Generacion de texto en ingles y coreano con plantilla de chat.
- Razonamiento con modo "think" y modo "non-think" (el modelo base dispone de ambos modos; las etiquetas think se manejan segun el prompt).
- Resolucion de problemas matematicos y tecnicos (AIME25, GPQA, LCB-v6 reportados por el autor del modelo base).
- Generacion de codigo (LiveCodeBench-v6 con 27,7 pass@1 en non-think segun el modelo base).
- Alineacion de seguridad reforzada mediante RL con recompensa hibrida; tasas de seguridad reportadas de 86,5 (Qwen3-235B como evaluador) y 98,1 (WildGuard) en modo non-think.
- Baja tasa de rechazos innecesarios (5,3 en WildGuard en modo non-think), lo que reduce la friccion en produccion.
- No se documenta soporte de tool calling, vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada en ingles y coreano: el modelo combina alineacion de seguridad estricta (98,1 en WildGuard) con baja tasa de rechazo (5,3), lo que reduce falsos bloqueos de consultas legitimas en produccion.
- Moderacion asistida y generacion de respuestas seguras: la integracion de Qwen3Guard en el RL permite usar el modelo como generador de respuestas con garantias, evitando contenido danino en chat publico.
- Despliegue en hardware Tenstorrent Blackhole (TT-QuietBox 2): con 1 chip se obtienen 119,87 tokens/s en estables (BFP4) con 74,5 W, util para servidores edge o entornos con restricciones de potencia.
- Aplicaciones edge de bajo consumo: el pack BFP4 consume 0,622 J/token en 1 chip Blackhole, adecuado para despliegues con presupuesto energetico ajustado.
- Escalado multi-chip con TP2/TP4 sobre fabric Tenstorrent: el modelo documenta throughput de 170,65 tok/s en 2 chips BFP4 y 155,64 en 4 chips, util para servir cargas concurrentes sin GPU NVIDIA.
- Investigacion en cuantizacion block-floating-point: el repositorio incluye las herramientas `tensix-bfp-gptq` y los KL medios frente a BF16, lo que permite estudiar el impacto de BFP4/BFP8 en modelos de 4B.
- Evaluacion comparativa de modelos seguros: los resultados de Safety Rate, Refusal, ArenaHard-v2, AIME25, LCB-v6 y GPQA del modelo base permiten usarlo como baseline en estudios de alineacion.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: si las cargas son de codigo y no requieren tool calling, el modelo base reporta 27,7 pass@1 en LiveCodeBench-v6, suficiente para autocompletado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, batch 1, traced decode, MTP off, ttnn 0.83.0, tensix-runner):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| bfp4-packed | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| bfp4-packed | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| bfp8-packed | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| bfp8-packed | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| bfp8-packed | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

Fidelidad y calidad:

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 | Coincidencia greedy vs Transformers |
|---|---:|---:|---|
| bfp4-packed | 3,612 | 0,067216 | 31+1/32 |
| bfp8-packed | 5,428 | 0,001148 | 32/32 |

Metadatos de evaluacion: KL sobre 16.240 posiciones en ingles y coreano (plantilla plana y de chat); PCC minimo por capa >= 0,999975 en BFP8 con 1, 2 y 4 chips.

Rendimiento del modelo base Qwen3-4B-SafeRL (reportado por el autor del modelo base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |

## Requisitos de hardware
- Despliegue objetivo: aceleradores Tenstorrent Blackhole (p300c, 180 W TDP). El pack BFP4 ocupa 3,612 GB empaquetados y cabe en 1 chip; el pack BFP8 ocupa 5,428 GB y tambien en 1 chip, aunque con menor throughput.
- No se documentan requisitos de VRAM en GPU NVIDIA/AMD en la informacion proporcionada.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) sobre tt-metal/ttnn 0.83.0; las herramientas `tensix-bfp-gptq` permiten desempaquetar a BF16 (`python -m tensix_bfp.packed unpack`) si se requiere ejecutar en otras pilas.
- Latencia y throughput documentados: 119,87 tok/s (BFP4, 1 chip), 170,65 tok/s (BFP4, 2 chips), 155,64 tok/s (BFP4, 4 chips); 87,60 / 134,66 / 142,89 tok/s en BFP8 con 1/2/4 chips respectivamente (todas cifras en regimen steady, batch 1).
- Consumo: 74,5 W en BFP4 1 chip; 125,4 W en BFP4 2 chips; 201,1 W en BFP4 4 chips.
- Eficiencia energetica: 0,622 J/tok (BFP4, 1 chip) frente a 0,816 J/tok (BFP8, 1 chip).
- No se proporcionan datos de rendimiento en vLLM, llama.cpp, Ollama o TGI porque los pesos estan empaquetados como tiles Tensix, no como GGUF ni safetensors convencionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento (BFP4 1 chip) |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 (este modelo) | ~4B (no confirmado en la ficha) | No disponible | Apache 2.0 | Tenstorrent Blackhole | 119,87 tok/s steady, 0,622 J/tok |
| Qwen/Qwen3-4B-SafeRL | ~4B | No disponible | Apache 2.0 | GPU convencional | No disponible |
| Qwen/Qwen3-4B | ~4B | No disponible | Apache 2.0 | GPU convencional | No disponible |

No hay mas modelos comparables en hardware Tenstorrent documentados en la informacion proporcionada. La comparativa de rendimiento frente a variantes BF16 del mismo modelo base no esta publicada; solo se da el KL frente a BF16 (0,0672 en BFP4, 0,0011 en BFP8).

## Limitaciones y advertencias
- Los pesos estan empaquetados como tiles Tensix: no son directamente cargables en vLLM, llama.cpp, Ollama, TGI ni en `transformers` sin desempaquetar a BF16.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0672 frente a BF16, muy superior a la de BFP8 (0,0011). En tareas sensibles a precision (matematicas, codigo) conviene evaluar el impacto antes de produccion.
- Solo se declaran idiomas ingles y coreano; el rendimiento en castellano no esta documentado.
- La alineacion de seguridad proviene de Qwen3Guard-Gen-4B y de una recompensa RL; persiste riesgo de alucinacion en hechos, citas y codigo, como en cualquier LLM de 4B.
- El modelo hereda los sesgos del modelo base Qwen3-4B y los de los evaluadores usados en RL (Qwen3Guard-Gen-4B y WorldPM-HelpSteer2).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y la licencia upstream del modelo base.
- La model card aclara que es un proyecto comunitario de Xylolabs y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento fueron realizadas en Blackhole p300c a 180 W TDP con clocks de fabrica, batch 1 y MTP desactivado; otros entornos pueden dar cifras distintas.
- Los benchmarks del modelo base (Safety Rate, AIME25, LCB-v6, GPQA) no se han re-medido sobre la version cuantizada en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo referenciado en tags: arxiv:2510.14276
