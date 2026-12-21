# prithivMLmods/PhotoAgent-UGC-Reward-7B-GGUF

## Resumen

PhotoAgent-UGC-Reward-7B es un modelo de recompensa multimodal (image-text-to-text) de 7B parametros, desarrollado por Mingde y publicado en formato GGUF por prithivMLmods. Se presenta como parte del paper ICML 2026 Oral *PhotoAgent: Exploratory Visual Aesthetic Planning with Large Vision Models* (arXiv:2602.22809) y esta disenado para evaluar la calidad estetica de fotografias generadas por usuarios (UGC, *user-generated content*) en una escala numerica de 1 a 5.

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct en bfloat16 y se optimiza mediante Group Relative Policy Optimization (GRPO) sobre el dataset UGC-Edit (~7.000 fotos reales curadas de LAION Aesthetic y RealQA, normalizadas a la escala 1-5). Su proposito dentro de PhotoAgent es proporcionar senal estetica fina dentro del bucle de planificacion MCTS, complementando a CLIP, aesthetic quality e ImageReward con un peso de 0,8 en el evaluador de conjunto.

Su relevancia actual radica en que ofrece una alternativa de codigo abierto (licencia MIT) para evaluacion estetica orientada a fotografia de usuario real, no a fotografia de estudio, con resultados zero-shot medidos en el benchmark humano externo PARA (0,7390 PLCC / 0,7560 SRCC en Aesthetic; 0,7577 PLCC / 0,7702 SRCC en Content).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (inicializado desde Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q4_K_M, Q4_K_S, Q4_1, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; proyector multimodal en BF16, F16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (via llama.cpp); modelo base original en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un LLM de 7B parametros. Sobre esa base en bfloat16 se aplica un ajuste con Group Relative Policy Optimization (GRPO), una tecnica de optimizacion por politicas que compara respuestas dentro de un grupo para refinar la senal de recompensa. El resultado es un modelo de recompensa que emite una puntuacion numerica de 1 a 5 dentro de etiquetas `<answer> </answer>`, que se normaliza como `(rating - 1) / 4` para integrarse en el evaluador de PhotoAgent.

El entrenamiento se realiza sobre UGC-Edit, un conjunto de aproximadamente 7.000 fotografias reales capturadas por usuarios, curadas a partir de LAION Aesthetic y RealQA y normalizadas a la escala 1-5. El enfasis en fotografia de usuario (en lugar de fotografia de estudio) es una decision de diseno relevante: evita que el modelo penalice imagenes cotidianas por no cumplir criterios de calidad profesional. La evaluacion zero-shot se realiza sobre el benchmark humano externo PARA, con correlaciones de Pearson (PLCC) y Spearman (SRCC) reportadas en dos dimensiones: Aesthetic y Content.

## Capacidades

- Evaluacion estetica multimodal: recibe imagen y texto y devuelve una puntuacion numerica 1-5 dentro de etiquetas `<answer> </answer>`.
- Razonamiento visual sobre fotografias de usuario (UGC), orientado a calidad estetica y de contenido.
- Soporte de vision via proyector multimodal (ficheros `mmproj` en BF16, F16 y Q8_0).
- Integracion como reward model en bucles de planificacion (MCTS) y en pipelines de RL/GRPO.
- Capacidad conversacional e image-text-to-text heredada de la base Qwen2.5-VL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion automatica de calidad estetica en plataformas UGC: el modelo puntua fotos subidas por usuarios en una escala 1-5, permitiendo filtrar, ordenar o moderar contenido visual sin revision humana previa.
- Bucle de planificacion MCTS en agentes de edicion fotografica: PhotoAgent lo usa como uno de los evaluadores del conjunto (peso 0,8 junto a CLIP, aesthetic quality e ImageReward) para guiar la busqueda de ediciones candidatas.
- Entrenamiento con RL/GRPO de generadores de imagen: el modelo actua como reward model para optimizar politicas de edicion o generacion fotografica orientadas a fotografia realista de usuario.
- Ranking de resultados en buscadores o galerias de imagenes: la puntuacion estetica 1-5 puede usarse como feature de ordenacion en un pipeline de recuperacion visual.
- Control de calidad en pipelines de curacion de datasets: permite anotar automaticamente datasets de imagenes con una metrica estetica continua y consistente.
- Investigacion en estetica computacional: evaluacion zero-shot sobre benchmarks humanos como PARA para comparar metodos de evaluacion estetica.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF (desde Q2_K de 3,02 GB hasta BF16 de 15,2 GB) permiten ejecutar el modelo en hardware consumer via llama.cpp.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre el benchmark humano externo PARA:

| Benchmark | Metrica | Aesthetic | Content |
|---|---|---|---|
| PARA | PLCC | 0,7390 | 0,7577 |
| PARA | SRCC | 0,7560 | 0,7702 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM, sin proyector multimodal):
  - Q2_K: ~3,0 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~3,5-4,1 GB
  - Q4_K_S / Q4_K_M / Q4_1: ~4,5-4,9 GB
  - Q5_K_S / Q5_K_M / Q5_1: ~5,3-5,8 GB
  - Q6_K: ~6,3 GB
  - Q8_0: ~8,1 GB
  - BF16: ~15,2 GB
- Proyector multimodal adicional: 856 MB (Q8_0), 1,35 GB (F16) o 1,36 GB (BF16).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M (~4,7 GB) o Q5_K_M (~5,4 GB) en tarjetas de 8 GB o mas; Q8_0 requiere ~9 GB efectivos con el proyector.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Transformers (>=4.57,<5) en BF16, vLLM (registrado como `ugc-reward-7b`) y text-generation-inference.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para construir una tabla con alternativas (por ejemplo, otros reward models esteticos como ImageReward o aesthetic predictors de CLIP). Los unicos datos de rendimiento disponibles son las correlaciones PLCC/SRCC sobre PARA indicadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en ingles; el soporte multilingue no esta documentado.
- La salida es una puntuacion 1-5 dentro de etiquetas `<answer> </answer>`: cualquier uso en produccion debe parsear y validar ese formato, y contemplar posibles respuestas mal formadas.
- Es un reward model especializado en estetica de fotografia UGC; no debe usarse como evaluador general de calidad de imagen ni como modelo conversacional de proposito general.
- Riesgo de alucinacion y de sesgo estetico derivado de los datos de entrenamiento (LAION Aesthetic, RealQA): puede favorecer ciertos estilos o composiciones presentes en esos conjuntos.
- La licencia MIT permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe verificarse antes de redistribuir o desplegar en produccion.
- El contexto maximo no esta documentado en la informacion disponible; no debe asumirse una ventana larga sin verificacion.
- El repo GGUF ocupa 78,1 GB por incluir todas las cuantizaciones; en produccion conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/PhotoAgent-UGC-Reward-7B-GGUF
- Modelo base: https://huggingface.co/Mingde/PhotoAgent-UGC-Reward-7B
- Modelo Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper PhotoAgent (arXiv:2602.22809): https://arxiv.org/abs/2602.22809
- llama.cpp: https://github.com/ggml-org/llama.cpp
