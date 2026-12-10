# speakleash/Bielik-11B-v3.2-DFlash-MLX-4bit

## Resumen

Bielik-11B-v3.2-DFlash-MLX-4bit es un modelo borrador (draft model) para decodificacion especulativa, publicado por Speakleash, el consorcio polaco de IA abierta. No es un modelo generativo autonomo: se usa junto a un modelo objetivo (target) de mayor tamano, en este caso una exportacion local a MLX de Bielik-11B-v3.2-Instruct, para acelerar la inferencia mediante la tecnica DFlash. El borrador propone tokens candidatos que el modelo grande verifica en paralelo, reduciendo el coste por token generado.

El modelo se distribuye en formato MLX con cuantizacion afina de 4 bits en grupos de 64, mientras que el selector de candidatos DFlash2 y el embedding de mascara entrenado se mantienen en BF16. Pese a que el nombre comercial hace referencia a "11B", los pesos reales del repositorio suman 1.174.455.552 parametros (aproximadamente 1,17 mil millones), coherente con su funcion de borrador ligero frente al modelo objetivo de 11 mil millones.

Es relevante ahora porque permite ejecutar Bielik-11B en hardware Apple Silicon con aceleracion especulativa, algo que hasta hace poco requeria infraestructura GPU dedicada. La licencia Apache 2.0 y el soporte nativo de MLX lo hacen atractivo para despliegues locales en Mac con modelos de idioma polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador DFlash para decodificacion especulativa, basado en Qwen3) |
| Parametros totales | 1.174.455.552 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina de 4 bits con grupos de 64; selector DFlash2 y embedding de mascara en BF16 |
| Idiomas soportados | no disponible (el modelo base Bielik esta orientado al polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en la familia Qwen3, adaptado por Speakleash mediante la tecnica DFlash. Incorpora un selector de candidatos DFlash2 y un embedding de mascara entrenado que se conservan en BF16 para preservar la precision de la seleccion de tokens candidatos, mientras el resto de pesos se cuantiza a 4 bits afinos en grupos de 64. El checkpoint fuente corresponde a la revision `30dd3bd7ae3044829f06d7705c3edaf2d7d86c27` del modelo `SPKL-Internal/Bielik-11B-v3.2-DFlash`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo esta disenado para ejecutarse con MLX 0.32.4, mlx-lm 0.32.2 y el runtime fijado de z-lab, lo que implica una dependencia estricta de versiones concretas para garantizar la compatibilidad del borrador con el modelo objetivo.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone multiples tokens candidatos que el modelo objetivo Bielik-11B-v3.2-Instruct verifica en paralelo.
- Integracion con el ecosistema MLX para Apple Silicon, incluyendo streaming de generacion token a token.
- Compatibilidad con el chat template del tokenizer del modelo objetivo, incluyendo mensajes con rol de usuario y prompt de generacion.
- Soporte de cuantizacion mixta: pesos principales en 4 bits, componentes criticos (selector DFlash2 y embedding de mascara) en BF16.
- No es un modelo autonomo: no genera texto por si mismo sin el modelo objetivo asociado.
- Capacidades multilingues: no disponibles de forma explicita, si bien hereda el perfil del modelo base Bielik, orientado al polaco.

## Casos de uso

- Aceleracion de inferencia local en Mac: desplegar Bielik-11B-v3.2-Instruct en un Mac con Apple Silicon usando este borrador para reducir la latencia por token generado, aprovechando MLX y la decodificacion especulativa.
- Prototipado de asistentes en polaco: construir un chatbot local en polaco con Bielik-11B como objetivo y este borrador para mantener tiempos de respuesta aceptables en hardware de consumo.
- Investigacion en decodificacion especulativa: usar el par borrador-objetivo como banco de pruebas para medir tasas de aceptacion de tokens y ganancias de throughput en MLX.
- Despliegue en entornos con restricciones de privacidad: ejecutar generacion de texto sensible en local sin enviar datos a la nube, combinando el borrador con el modelo objetivo en el mismo equipo.
- Evaluacion comparativa de tecnicas de aceleracion: contrastar DFlash frente a otras tecnicas de decodificacion especulativa en el mismo modelo objetivo y hardware.
- Integracion en pipelines de generacion por lotes: reducir el coste computacional total en tareas de generacion masiva de texto en polaco donde el throughput importa mas que la latencia individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador ocupa aproximadamente 0,7 GB en disco (repo de 0,7 GB); en memoria, la cuantizacion de 4 bits del cuerpo principal mas los componentes BF16 requiere del orden de 1-2 GB adicionales al modelo objetivo.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) por el soporte nativo de MLX; no se documenta soporte para GPU NVIDIA en esta variante.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar tambien el modelo objetivo de 11B (tipicamente 16 GB o mas).
- Opciones de despliegue: MLX 0.32.4, mlx-lm 0.32.2 y el runtime fijado de z-lab (commit `1a3834c3bcadca24a3b996ef102ec8dd957514a0`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash-MLX-4bit | 1,17 B (borrador) | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Bielik-11B-v3.2-Instruct | 11 B (objetivo) | no disponible | safetensors | no disponible | Hugging Face |
| Borradores EAGLE / Medusa para Llama | no disponible | no disponible | safetensors / GGUF | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Bielik-11B-v3.2-Instruct exportado a MLX para funcionar; no genera texto por si solo.
- Dependencia estricta de versiones: MLX 0.32.4, mlx-lm 0.32.2 y el runtime fijado de z-lab; versiones distintas pueden romper la compatibilidad.
- Solo Apple Silicon: la variante MLX no esta pensada para GPU NVIDIA ni para despliegues en servidor convencionales.
- Idiomas: la informacion disponible no detalla los idiomas soportados; el modelo base Bielik esta orientado al polaco, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: heredado del modelo objetivo; el borrador no corrige errores factuales, solo acelera la generacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y del runtime de z-lab antes de un despliegue en produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la tasa de aceptacion de tokens ni de la ganancia real de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash-MLX-4bit
- Modelo base: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash
- Repositorio del runtime z-lab: https://github.com/z-lab/dflash
- Script de runtime fijado: https://raw.githubusercontent.com/z-lab/dflash/1a3834c3bcadca24a3b996ef102ec8dd957514a0/dflash/model_mlx.py
- Organizacion Speakleash: https://huggingface.co/speakleash
