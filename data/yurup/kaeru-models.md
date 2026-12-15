# Yurup/kaeru-models

## Resumen

Kaeru Models es una familia de modelos ligeros de lenguaje para conversión de kana a kanji y predicción de texto en japones, desarrollados por Yurup como motor de un IME (metodo de entrada) llamado Kaeru IME. El proyecto incluye tres variantes de tamano —large (97,7 M parametros), medium (55,9 M) y small (33,6 M)— derivadas de la arquitectura Qwen3, disenadas para aprovechar el contexto anterior y posterior de la frase al convertir lecturas en kana a kanji, asi como para corregir ortografia en ingles y predecir la siguiente palabra.

La relevancia de esta familia reside en su eficiencia: el modelo grande en cuantizacion Q5_K_M ocupa solo 67,3 MiB y funciona con `llama.cpp` en CPU, lo que permite integrarlo en un IME local sin depender de la nube. Frente a alternativas como zenz-v3.2 o sweet-zenz, la familia Kaeru anade soporte bilingue japones-ingles y una evaluacion especifica de contexto derecho (derecha de la lectura), con ganancias de hasta 36 puntos porcentuales.

El repositorio contiene nueve archivos GGUF con cuantizaciones Q8_0, Q5_K_M y Q4_K_M para cada variante, y el autor recomienda `kaeru-large-Q5_K_M.gguf` como opcion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, GQA) |
| Parametros totales | 97.738.240 (kaeru-large); 55,9 M (medium); 33,6 M (small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (GGUF) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Detalle por variante segun la model card:

| Modelo | Parametros | Capas / dimension | GQA | Archivo recomendado | Tamano |
|---|---|---|---|---|---|
| kaeru-large | 97,7 M | 14L x d768 | 12/3 | kaeru-large-Q5_K_M.gguf | 67,3 MiB |
| kaeru-medium | 55,9 M | 8L x d768 | 12/3 | kaeru-medium-Q5_K_M.gguf | 39,3 MiB |
| kaeru-small | 33,6 M | 10L x d512 | 8/2 | kaeru-small-Q4_K_M.gguf | 21,2 MiB |

## Arquitectura y entrenamiento

La familia Kaeru emplea una arquitectura transformer decoder-only basada en Qwen3, con atencion de consultas agrupadas (GQA) y dimensiones reducidas adaptadas a inferencia en CPU. Las tres variantes comparten el mismo diseno pero difieren en profundidad y dimension del modelo: large usa 14 capas con d=768 y GQA 12/3; medium usa 8 capas con d=768 y GQA 12/3; small usa 10 capas con d=512 y GQA 8/2.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realiza mediante Kaeru-Bench v1.0 (1.073 preguntas en BF16) con ejes especificos: cobertura de homofonos (A), idiomas compuestos (B1), predicados (B2), diez dominios (C), japones-ingles (D) y contexto derecho (E). El modelo esta orientado a tareas de conversion kana-kanji y prediccion de texto, no a generacion abierta general.

## Capacidades

- Conversion kana-kanji con contexto: utiliza el contexto anterior y posterior de la lectura para seleccionar el kanji correcto entre homofonos.
- Cobertura de homofonos: evaluacion con recall@10 en el eje A de Kaeru-Bench (87,3 en large).
- Correccion ortografica en ingles: puntuacion de 87,5 en el eje D (EnSp) para large y medium, y 100,0 para small.
- Prediccion de texto y siguiente palabra en japones e ingles.
- Procesamiento bilingue japones-ingles en un mismo modelo.
- Modo de decodificacion greedy y beam search con restricciones de lectura (beam con alpha=0,35).
- Compatible con `llama.cpp` para inferencia local en CPU.
- No dispone de tool calling, capacidades de agente ni vision segun la informacion disponible.

## Casos de uso

- Motor de conversion para IME en escritorio: el modelo convierte lecturas en kana a kanji aprovechando el contexto de la frase, con latencias de 15,2 ms (greedy) a 36,0 ms (beam) en small Q4_K_M, adecuado para escritura interactiva en CPU.
- IME en dispositivos con recursos limitados: kaeru-small Q4_K_M ocupa 21,2 MiB y puede ejecutarse en CPU de 4 hilos, lo que permite integrarlo en portatiles, Raspberry Pi o entornos embebidos.
- Correccion ortografica en ingles dentro de un editor: el eje D (EnSp) alcanza 87,5-100,0, por lo que puede corregir errores tipograficos en tiempo real en documentos bilingues.
- Prediccion de siguiente palabra en japones: util para autocompletado en campos de formulario, buscadores o editores de texto, con ganancias de contexto derecho de hasta +36,0 puntos en large.
- Transcripcion asistida de texto japones: conversion de transcripciones foneticas (kana) a texto con kanji correctos en flujos de dictado o subtitulado.
- Normalizacion de texto japones en pipelines de datos: conversion de lecturas a kanji para indexacion, busqueda o analisis morfologico en corpus japoneses.
- Evaluacion comparativa de motores IME: Kaeru-Bench v1.0 permite medir calidad de conversion frente a zenz-v3.2 o sweet-zenz en entornos de investigacion.

## Benchmarks y rendimiento

Resultados de Kaeru-Bench v1.0 en BF16 (evaluacion propia del autor):

| Modelo (BF16) | JP-Core | Bilingual-All | Homofonos (A) R@10 / FullSet | Idiomas (B1) Top-1 | Predicados (B2) Top-1 | 10 dominios (C) Top-1 (CER) | JP-EN (D) EnSp / Guard | Contexto derecho (E) With-R (Gain) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| kaeru-large (97,7 M) | 87,0 | 84,2 | 87,3 / 66,6% | 91,3% | 94,3% | 84,4% (1,99%) | 87,5 / 80,0% | 80,9% (+36,0 pt) |
| kaeru-medium (55,9 M) | 82,1 | 80,5 | 86,2 / 62,0% | 87,4% | 91,1% | 76,8% (3,24%) | 87,5 / 86,7% | 73,0% (+30,3 pt) |
| kaeru-small (33,6 M) | 78,2 | 76,8 | 85,3 / 61,1% | 84,2% | 85,4% | 69,2% (4,26%) | 100,0 / 73,3% | 70,8% (+25,8 pt) |
| zenz-v3.2-small (~90 M) | 82,5 | 72,5 | 76,6 / 48,5% | 90,9% | 91,1% | 84,0% (1,74%) | 0,0 / 0,0% | 75,3% (+33,7 pt) |
| sweet-zenz-v1.2-small (~90 M) | 81,0 | 72,4 | 89,9 / 72,6% | 91,3% | 93,5% | 82,7% (1,92%) | 0,0 / 0,0% | 50,6% (+7,9 pt) |
| sweet-zenz-v1.2-xsmall (~23 M) | 74,2 | 65,1 | 86,4 / 62,6% | 78,7% | 83,7% | 66,2% (4,68%) | 0,0 / 0,0% | 58,4% (+21,4 pt) |
| zenz-v3.2-xsmall (~23 M) | 65,8 | 58,3 | 42,0 / 14,2% | 80,3% | 82,1% | 67,9% (4,58%) | 0,0 / 0,0% | 69,7% (+39,3 pt) |

Resultados GGUF con decodificacion greedy (`raw-greedy`):

| Modelo / cuantizacion | Tamano | AJIMEE Top-1 | MinCER | Largo (>25) | Sweet9 Exact / Relax | v9 Blind (JP/EN) | v10 Blind (JP [JIS2] / EN) |
|---|---:|---:|---:|---:|---:|---:|---:|
| kaeru-large Q8_0 | 99,6 MiB | 87,5% | 1,20% | 80,0% | 93,3 / 96,0% | 88,0 / 64,4% | 85,0 [96,7] / 69,0% |
| kaeru-large Q5_K_M | 67,3 MiB | 85,5% | 1,47% | 77,7% | 93,0 / 96,0% | 87,0 / 64,4% | 86,0 [100,0] / 69,0% |
| kaeru-medium Q5_K_M | 39,3 MiB | 80,5% | 2,57% | 71,8% | 92,3 / 95,3% | 84,0 / 66,2% | 85,0 [96,7] / 68,0% |
| kaeru-medium Q4_K_M | 34,7 MiB | 78,0% | 2,83% | 68,2% | 91,3 / 94,3% | 85,0 / 66,2% | 84,0 [93,3] / 65,0% |
| kaeru-small Q5_K_M | 23,9 MiB | 73,5% | 3,95% | 67,1% | 91,0 / 94,3% | 83,0 / 61,9% | 79,0 [93,3] / 72,0% |
| kaeru-small Q4_K_M | 21,2 MiB | 71,0% | 4,27% | 65,9% | 91,7 / 95,0% | 84,0 / 63,8% | 79,0 [93,3] / 69,0% |

Resultados GGUF con beam search restringido por lectura (CPU 4 hilos, alpha=0,35, 1.200 preguntas):

| Modelo / cuantizacion | Tamano | AJIMEE Top-1 (Top-3) | MinCER | Largo (>25) | Sweet9 Exact / Relax | JP-EN (EnJP / EnSp) | v9 Blind (JP/EN) | v10 Blind (JP [JIS2] / EN) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| kaeru-large Q8_0 | 99,6 MiB | 89,5% (94,5%) | 1,03% | 82,3% | 93,7 / 96,7% | 100 / 95% | 85,0 / 70,6% | 84,0 [100,0] / 70,0% |
| kaeru-large Q5_K_M | 67,3 MiB | 89,0% (93,5%) | 1,03% | 82,3% | 94,0 / 96,7% | 100 / 90% | 88,0 / 69,4% | 85,0 [100,0] / 69,0% |
| kaeru-large Q4_K_M | 58,2 MiB | 90,0% (94,5%) | 1,49% | 84,7% | 94,0 / 96,7% | 100 / 85% | 88,0 / 68,8% | 85,0 [100,0] / 71,0% |
| kaeru-medium Q5_K_M | 39,3 MiB | 81,5% (91,0%) | 2,08% | 70,6% | 91,0 / 94,7% | 95 / 95% | 87,0 / 70,6% | 81,0 [96,7] / 70,0% |
| kaeru-medium Q4_K_M | 34,7 MiB | 79,0% (90,5%) | 2,71% | 69,4% | 90,7 / 93,3% | 95 / 95% | 85,0 / 70,6% | 80,0 [96,7] / 68,0% |
| kaeru-small Q4_K_M | 21,2 MiB | 74,5% (85,0%) | 3,32% | 69,4% | 90,7 / 92,7% | 95 / 90% | 85,0 / 70,6% | 76,0 [90,0] / 74,0% |
| kaeru-small Q5_K_M | 23,9 MiB | 73,0% (84,5%) | 3,78% | 69,4% | 90,3 / 93,0% | 95 / 85% | 87,0 / 68,8% | 74,0 [90,0] / 78,0% |
| sweet-zenz-v1.2-small Q8_0 (ref.) | 94,4 MiB | 88,5% (no disp.) | 1,62% | no disp. | 88,7 / 94,0% | solo JP | 89,0 / no disp. | no disp. |
| zenz-v3.2-small Q5_K_M (ref.) | 70,4 MiB | 85,5% (no disp.) | no disp. | no disp. | no disp. | no disp. | no disp. | no disp. |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; el archivo mas grande (Q8_0 de large) ocupa 99,6 MiB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en todas las gamas, incluidas iGPU y dispositivos embebidos.
- Opciones de despliegue: `llama.cpp` (soporte nativo GGUF), Ollama (compatible con GGUF), y cualquier runtime que cargue GGUF.
- Latencia y throughput: segun la model card, en CPU de 4 hilos: kaeru-small Q4_K_M con greedy 15,2 ms y beam 36,0 ms; kaeru-medium Q4_K_M con greedy 27,3 ms y beam 54,1 ms; kaeru-large Q4_K_M con beam 78,7 ms. El throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JP-Core | Bilingual-All | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| kaeru-large | 97,7 M | no disponible | 87,0 | 84,2 | CC-BY-SA-4.0 | GGUF en Hugging Face |
| kaeru-medium | 55,9 M | no disponible | 82,1 | 80,5 | CC-BY-SA-4.0 | GGUF en Hugging Face |
| kaeru-small | 33,6 M | no disponible | 78,2 | 76,8 | CC-BY-SA-4.0 | GGUF en Hugging Face |
| zenz-v3.2-small | ~90 M | no disponible | 82,5 | 72,5 | no disponible | no disponible |
| sweet-zenz-v1.2-small | ~90 M | no disponible | 81,0 | 72,4 | no disponible | no disponible |
| sweet-zenz-v1.2-xsmall | ~23 M | no disponible | 74,2 | 65,1 | no disponible | no disponible |

Kaeru-large supera en JP-Core y Bilingual-All a los modelos zenz y sweet-zenz de tamano similar, mientras que kaeru-small compite con sweet-zenz-v1.2-xsmall en el rango de 23 M de parametros.

## Limitaciones y advertencias

- El modelo esta especializado en conversion kana-kanji y prediccion de texto; no es un modelo de proposito general y su rendimiento en generacion abierta no esta evaluado.
- La model card no documenta sesgos conocidos ni datos sobre alucinacion; al ser un modelo de tarea especifica el riesgo de alucinacion en su dominio es bajo, pero no hay evaluacion publica al respecto.
- La longitud de contexto no esta especificada en la informacion disponible.
- Soporte bilingue limitado a japones e ingles; no hay datos sobre otros idiomas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir derivados bajo la misma licencia; es una restriccion relevante para productos propietarios.
- El proyecto Kaeru IME (aplicacion) no estaba publicado en el momento de la model card ("proximamente").
- Solo 3 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica baja adopcion y poca validacion externa.
- Los benchmarks son propios del autor (Kaeru-Bench v1.0) y no han sido replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Yurup/kaeru-models
- Archivo recomendado (large Q5_K_M): https://huggingface.co/Yurup/kaeru-models/resolve/main/kaeru-large-Q5_K_M.gguf
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
