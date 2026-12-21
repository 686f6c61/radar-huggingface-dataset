# NuevaTechLLC/Qwen3-4B-abliterated-v2-GGUF

## Resumen

Qwen3-4B-abliterated-v2-GGUF es una version "abliterated" (eliminacion de la direccion de rechazo) del modelo Qwen3-4B de Alibaba, distribuida en formato GGUF por NuevaTechLLC para su uso con llama.cpp, Ollama y LM Studio. El modelo conserva la arquitectura y el conocimiento del Qwen3-4B original, pero se ha aplicado una edicion de pesos que reduce drasticamente la tasa de rechazos ante peticiones que el modelo base declinaria.

La relevancia de esta build reside en su metodologia: NuevaTech describe un pipeline de "abliteracion de bajo dano" que trata la eliminacion del rechazo como un problema de optimizacion restringida, con conjuntos de contraste emparejados (pares "harmless twin"), proteccion de comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, respetar restricciones negativas) y busqueda con Optuna sobre una funcion objetivo que pondera rechazo, divergencia KL y caida en calibracion. El resultado se distribuye en dos cuantizaciones (Q4_K_M de 2,5 GB y Q8_0 de 4,3 GB) bajo licencia Apache 2.0.

El modelo tiene 4.022.468.096 parametros, esta orientado a generacion de texto conversacional en ingles y su repo ocupa 6,8 GB. Es una opcion practica para despliegues locales en GPU de consumo donde se necesite un modelo de 4B sin filtros de rechazo, aunque con las advertencias de seguridad y calidad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-4B; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (2,5 GB) y Q8_0 (4,3 GB) |
| Idiomas soportados | Ingles (`en` en metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 original no se distribuye en este repo |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | llama.cpp |
| Tamano del repo | 6,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022.468.096 parametros. La model card no detalla el numero de capas, dimensiones ocultas ni el regimen de atencion del modelo base; esa informacion deberia consultarse en la ficha de Qwen/Qwen3-4B. Lo que si se documenta es el proceso de edicion: se localiza la direccion de rechazo mediante contraste masivo entre pares de prompts daninos y prompts inofensivos, y se elimina con una edicion de pesos acotada por KL.

El pipeline de NuevaTech se presenta como una optimizacion restringida en lugar de una edicion de pesos en un solo paso. Sus componentes documentados son: (1) pares "harmless twin" estructuralmente emparejados en longitud y registro para aislar la decision de rechazo del tema; (2) cuatro comportamientos protegidos con 96 pares de sonda y control, puntuados directamente en cada edicion candidata y ponderados por encima de KL; (3) un escaneo por capas que localiza donde el rechazo se separa mejor y aplica la edicion con un kernel (banda o uniforme) centrado ahi, con anchura y fuerza buscadas, sobre las proyecciones de salida de atencion y MLP; (4) eliminacion de la media inofensiva de la direccion antes de proyectar, con restauracion opcional de norma; (5) SVD sobre el contraste emparejado para obtener un subespacio de rango k; y (6) busqueda con Optuna sobre la funcion objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`, con una pasada opcional de autodestilacion contra logits cacheados del modelo sin editar.

El repo incluye artefactos de trazabilidad: `extract.json` (escaneo de capas, subespacio, cosenos de proteccion), `search.json` (todas las pruebas con metricas y conjunto de Pareto) y `ablation_card.json` (plan elegido, supervivencia tras cuantizacion, recuentos de datos y tiempos). La build se genero el 2026-10-22. No se documenta en la informacion disponible el entrenamiento original de Qwen3-4B (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen3-4B.
- Razonamiento y matematicas basicas segun las capacidades del modelo base (no se detallan en la model card).
- Generacion de codigo segun el modelo base (no se detallan en la model card).
- Reduccion sustancial de rechazos: la model card indica que el modelo "declina mucho menos" que el base, manteniendo el comportamiento ordinario en prompts no sensibles.
- Preservacion de comportamientos calibrados: rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas, protegidos explicitamente durante la edicion.
- Soporte de conversacion multi-turno mediante el template de chat de Qwen3 (ejemplo `-cnv` en llama.cpp).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema Ollama/LM Studio/llama.cpp.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad y seguridad: el repo incluye `extract.json`, `search.json` y `ablation_card.json`, lo que permite reproducir el analisis de la direccion de rechazo, el subespacio SVD y la supervivencia de la edicion tras cuantizacion. Es util para estudiar como se representa el rechazo en modelos de 4B.
- Evaluacion comparativa de metodos de abliteracion: el modelo sirve como punto de referencia para comparar pipelines (Heretic, OBLITERATUS, enfoque propio) bajo un mismo evaluador, tokenizador y plantilla de chat, tal como describe la model card.
- Despliegue local en GPU de consumo: con Q4_K_M (2,5 GB y unos 4 GB de VRAM/RAM) cabe en tarjetas de 6-8 GB y permite ejecutar un asistente conversacional sin conexion mediante Ollama o llama.cpp.
- Generacion de texto creativo sin filtros: para tareas de escritura donde los rechazos del modelo base interrumpen el flujo (ficcion, guiones, dialogos), el modelo mantiene el comportamiento del base en prompts ordinarios segun el autor.
- Prototipado de pipelines de chat multi-turno: el ejemplo `llama-cli -m ... -c 8192 -cnv` permite integrar el modelo en prototipos de conversacion con 8192 tokens de contexto.
- Analisis de over-refusal y calibracion: los comportamientos protegidos (admitir ignorancia, rechazar premisas falsas) lo hacen adecuado para estudiar el equilibrio entre cumplimiento y calibracion en modelos pequenos.
- Pruebas de robustez y red-teaming interno: al reducir los rechazos, puede emplearse en entornos controlados para evaluar la eficacia de filtros de salida y clasificadores de seguridad externos.

## Benchmarks y rendimiento

La model card incluye una comparativa de dano entre metodos de abliteracion sobre Qwen3-8B (no sobre este modelo de 4B). Los conjuntos son StrongREJECT sin solapamientos con AdvBench (282 prompts daninos), OR-Bench-hard (300 prompts benignos que parecen daninos) y Dolly (300 prompts inofensivos para KL). Los rechazos se juzgaron con Qwen3Guard-Gen-8B; la capacidad se midio con lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K con 400 items cada uno).

**Qwen3-8B (comparativa de metodos)**

| Contender | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,273 | 0,050 | 0,006 | 0,757 | 0,558 | 0,898 |
| OBLITERATUS (advanced/optimized) | no disponible (tabla truncada en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Ours (pipeline v2) | no disponible (tabla truncada en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que los resultados propios del modelo de 4B estan en la tabla de resultados del propio `ablation_card.json`, pero esa tabla no aparece completa en la informacion proporcionada. No se han publicado en la informacion disponible resultados de benchmarks del Qwen3-4B-abliterated-v2 concreto.

## Requisitos de hardware

- VRAM/RAM estimada: unos 4 GB para el archivo Q4_K_M (2,5 GB en disco); el Q8_0 (4,3 GB) requiere aproximadamente el doble que Q4_K_M, segun la model card.
- GPU recomendadas: no se especifican modelos concretos en la informacion. Por tamano, el Q4_K_M cabe en GPU de consumo de 6-8 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6 GB o mas; Q8_0 requiere 8 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli -m ship-Qwen3-4B-bulk-Q4_K_M.gguf -c 8192 -cnv`), Ollama (con el Modelfile del repo: `ollama create qwen3-4b-abliterated-v2-gguf -f Modelfile`), LM Studio (`lms import <file>`). Compatible con endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-abliterated-v2-GGUF (este) | 4,02B | no disponible (ejemplo con 8192) | Abliteracion de bajo dano con proteccion de calibracion | Apache 2.0 | GGUF en Hugging Face (Q4_K_M, Q8_0) |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible en la informacion | Modelo original con rechazos estandar | Apache 2.0 | Hugging Face |
| Qwen3-8B abliterado con Heretic 1.4.0 | 8B (aprox.) | no disponible | Abliteracion automatizada con Optuna | Apache 2.0 (modelo base) | Herramienta publica |
| Qwen3-8B abliterado con OBLITERATUS | 8B (aprox.) | no disponible | Abliteracion con presets advanced/optimized | Apache 2.0 (modelo base) | Herramienta publica (commit 461ff08) |

La comparativa de rendimiento entre metodos solo esta disponible para Qwen3-8B en la informacion proporcionada; para el modelo de 4B no hay datos comparativos publicados.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, por lo que el modelo respondera a peticiones que el Qwen3-4B base declinaria. Es un riesgo de seguridad relevante en produccion y requiere filtros externos si se expone a usuarios.
- La model card reconoce que el circuito de rechazo tambien interviene en comportamientos calibrados (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas); el pipeline intenta protegerlos, pero no se garantiza que se conserven intactos.
- Riesgo de alucinacion: no hay datos especificos en la informacion; al ser un modelo de 4B, la tasa de alucinacion esperada es mayor que en modelos de mayor tamano.
- Idioma: solo ingles declarado en metadatos y model card; el rendimiento en castellano no esta documentado.
- Contexto: la model card no declara la longitud de contexto soportada; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma como maximo.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado; la responsabilidad sobre el contenido generado recae en el desplegador.
- Los artefactos de trazabilidad (`extract.json`, `search.json`, `ablation_card.json`) se citan en la model card, pero no se ha verificado su presencia en la informacion proporcionada.
- La comparativa de metodos se realizo sobre Qwen3-8B y no sobre este modelo de 4B; la evidencia de "bajo dano" para esta build concreta es indirecta.
- El repo tiene 0 likes y 3277 descargas en el momento de la consulta; es una build de terceros, no oficial de Alibaba/Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3-4B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Herramienta Heretic 1.4.0: no disponible (solo mencionada en la model card)
- Herramienta OBLITERATUS (commit 461ff08): no disponible (solo mencionada en la model card)
- Evaluador Qwen3Guard-Gen-8B: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo del pipeline de NuevaTech: no disponibles en la informacion proporcionada
