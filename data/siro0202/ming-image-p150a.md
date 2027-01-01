# Siro0202/ming-image-p150a

## Resumen

Ming-Image p150a es un port en código (code-only) del modelo de generación de imágenes Ming-Image-0.2-Design, adaptado para ejecutarse sobre una única tarjeta Tenstorrent Blackhole p150a mediante TTNN. El repositorio, publicado por el usuario Siro0202 bajo licencia Apache-2.0, no distribuye pesos convertidos: el script `generate.py` descarga los safetensors originales (53 GB en 16 ficheros), verifica sus hashes SHA-256 y ejecuta todo el pipeline de difusión en el acelerador, sin servicio de inferencia alojado ni job server.

Su relevancia radica en que demuestra una inferencia text-to-image de alta resolución (2048×2048, salida RGBA PNG) íntegramente sobre hardware de Tenstorrent, un stack alternativo a las GPU convencionales. El rendimiento reportado es de 16,9 a 19,6 segundos por imagen en un proceso residente con kernels calientes (20,4 a 23,1 s sin la optimización de skipping), medido como media de 41 prompts nuevos.

Se trata de un repositorio en fase temprana: 0 descargas, 0 likes, tamaño de repo 0,0 GB (por ser code-only) y con advertencias explícitas del autor sobre la estabilidad al abrir la tarjeta directamente, un camino que, según la model card, no ha completado todavía una ejecución real en hardware.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline text-to-image tipo difusión; el modelo base Ming-Image-0.2-Design no detalla arquitectura en la información disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como ventana de contexto; el prompt admite hasta 766 tokens incluyendo 26 del chat template fijo |
| Tipos de cuantizacion | No disponible (se usan los safetensors originales sin cuantizar) |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors originales (16 ficheros + índices) y tokenizador originales, descargados en tiempo de ejecución |
| Resolución de salida | 1–4096 px por lado, ratio entre 1:4 y 4:1; por defecto 2048×2048 |
| Hardware objetivo | Tenstorrent Blackhole p150a (32 GB de memoria de tarjeta, 11×10 workers) |
| Software requerido | TTNN 0.82.0, firmware 19.17.1, compilador SFPI 7.93.0, Python 3.12 en Linux x86-64 |
| Estrategia de muestreo | Sampler Euler (mencionado en el modo mock) |

## Arquitectura y entrenamiento

La información disponible corresponde al port, no al modelo base. El repositorio es code-only: lee directamente los safetensors y el tokenizador de Ming-Image-0.2-Design (inclusionAI) y ejecuta el pipeline de generación sobre TTNN en una p150a. No se especifican en la información proporcionada detalles de la arquitectura interna (tipo de backbone, número de parámetros, uso de text encoder concreto) ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO).

Sí se documenta el funcionamiento del port: `generate.py` descarga 16 ficheros de tensores a una revisión fijada, los verifica con SHA-256 antes de usarlos y ejecuta una secuencia de 11 forwards del sampler Euler (según el modo mock). En el modo mock se menciona la etiqueta `ras314-f1011-m5`, que parece identificar la configuración de schedule (11 forwards, resolución/estrategia), aunque su significado exacto no está detallado en la información disponible. Existe una optimización opcional de skipping que reduce el tiempo por imagen de 20,4–23,1 s a 16,9–19,6 s en proceso residente.

## Capacidades

- Generación text-to-image a resoluciones de hasta 4096 px por lado, con salida en PNG RGBA.
- Soporte bilingüe en los prompts: inglés y coreano.
- Batch de imágenes en una sola ejecución mediante `--prompts` (lista JSON con `id`, `text` y `seed` opcional), compartiendo carga de pesos y apertura de tarjeta.
- Variaciones de un mismo prompt mediante repetición de `--seed` (semillas de 0 a 2⁶³−1).
- Determinismo mediante semilla entera configurable (por defecto 42).
- Validación estricta de prompts: rechaza prompts de más de 766 tokens (incluyendo 26 tokens del chat template fijo) y marcadores de imagen reservados.
- Modo diagnóstico en CPU (`--mock`) que ejecuta el sampler Euler con un campo de velocidad sintético para validar CLI, schedule, formas y escritor PNG.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Generación de ilustraciones y carteles a 2048×2048 en un flujo local sobre hardware Tenstorrent: el modelo produce PNG RGBA con prompts descriptivos (la model card muestra pósters de conciertos, encuadernadores y paisajes) y permite fijar resolución y semilla, lo que resulta adecuado para iterar variaciones controladas de una misma composición.
- Exploración de arquitecturas alternativas a GPU en entornos de investigación: un grupo con acceso a una p150a puede evaluar un pipeline text-to-image completo sobre TTNN sin depender de CUDA, midiendo latencias por imagen (16,9–19,6 s en proceso residente) dentro de sus propios benchmarks.
- Procesamiento por lotes de prompts: con `--prompts` en JSON, un equipo puede generar un conjunto de imágenes (la galería de 12 ejemplos de la model card se generó así) amortizando la carga de pesos y la apertura de la tarjeta en una sola ejecución.
- Diseño de material gráfico con transparencia: la salida RGBA permite integrar las imágenes directamente en composiciones o mockups sin recorte posterior.
- Prototipado de un servicio de generación de imágenes autogestionado: aunque no hay servicio alojado, el script puede envolverse en un proceso residente que mantenga los pesos cargados y atienda peticiones con ~17–20 s por imagen, evitando el coste de 2,3 minutos que supone un arranque en frío con pesos descargados.
- Verificación de integridad de modelos en cadena de suministro: el script compara cada fichero con el SHA-256 publicado en `evidence/originals.json` antes de usarlo, un patrón reutilizable en pipelines que descargan pesos de terceros.
- Evaluación de portabilidad del modelo base Ming-Image-0.2-Design: al leer directamente los safetensors y el tokenizador originales, el port sirve como referencia para quien quiera llevar el modelo a otro backend sin convertir checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas de calidad de imagen como FID o CLIP score).

Los únicos datos numéricos disponibles son de rendimiento en hardware:

| Medición | Valor |
|---|---|
| Tiempo por imagen 2048×2048 (proceso residente, con skipping) | 16,9–19,6 s (media de 41 prompts nuevos) |
| Tiempo por imagen 2048×2048 (proceso residente, sin skipping) | 20,4–23,1 s (media de 41 prompts nuevos) |
| Ejecución de una imagen desde cero con caché de pesos preparada | ~48 s (medido en la release anterior, sin contar apertura de tarjeta) |
| Ejecución de una imagen desde cero sin caché de pesos | ~2,3 minutos (medido en la release anterior, sin contar apertura de tarjeta) |
| Primera ejecución: descarga de pesos (53 GB) | 9 min a 100 MB/s; 70 min a 100 Mbit/s |
| Primera ejecución: verificación SHA-256 | 1–2 min |
| Primera ejecución: carga, warmup y generación | ~1–3 min |
| Forward passes del sampler Euler | 11 (según el modo mock) |

## Requisitos de hardware

- VRAM/memoria: se requiere una Tenstorrent Blackhole p150a; el sistema medido tenía 32 GB de memoria de tarjeta y 11×10 workers.
- GPU: no aplica; el port está escrito para TTNN. No se documenta soporte en GPU de NVIDIA, AMD ni en CPU más allá del modo mock diagnóstico.
- Cabe en GPU de consumo: no disponible (el repositorio no soporta GPU convencionales según la información disponible).
- Despliegue: ejecución mediante `generate.py` con Python 3.12 en Linux x86-64; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Software: firmware 19.17.1, TTNN 0.82.0, compilador SFPI 7.93.0 (instalado automáticamente en Debian/Ubuntu tras verificar su SHA-256; en otros sistemas debe instalarse en `/opt/tenstorrent/sfpi`).
- Disco: 55 GB libres mínimo, 80 GB con la caché de pesos opcional.
- Latencia y throughput: 16,9–19,6 s por imagen 2048×2048 en proceso residente, ~3–4 imágenes por minuto con skipping; el arranque en frío añade entre 48 s (con caché preparada) y 2,3 minutos (sin caché), además de la apertura de la tarjeta.
- Condiciones: dispositivo 0 reservado para el proceso, sin variables de simulador ni mock-cluster, máquina recién arrancada con nada más usando la tarjeta.

## Comparativa con modelos similares

| Modelo | Type | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ming-Image p150a (este repo) | Port code-only para Tenstorrent Blackhole p150a | No disponible | Prompt hasta 766 tokens | 16,9–19,6 s/imagen 2048×2048 en proceso residente | Apache-2.0 | Hugging Face (repo code-only, 0 descargas) |
| Ming-Image-0.2-Design (inclusionAI) | Modelo base text-to-image | No disponible | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Alternativas de text-to-image open source (p. ej. familia Stable Diffusion) | Difusión text-to-image | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite una comparativa cuantitativa fiable frente a modelos equivalentes; los dos primeros son el mismo modelo (uno es el port del otro) y no se han proporcionado datos de terceros.

## Limitaciones y advertencias

- El autor advierte explícitamente de que abrir la tarjeta directamente no está probado: todos los resultados de la model card provienen de un servidor de dispositivo persistente que ya había abierto la tarjeta, y `generate.py` fue testeado solo con mocks. En sus pruebas, abrir la tarjeta poco después de que otro proceso la cerrase en ocasiones dejó la tarjeta colgada, con recuperación solo tras `tt-smi -r 0`.
- Riesgo de alucinación visual: la model card incluye 12 ejemplos con sus prompts y "los errores visibles" de cada uno, lo que sugiere imperfecciones estructurales documentadas en la generación; no se cuantifica su tasa.
- Restricción de longitud de prompt: se rechazan los prompts de más de 766 tokens (incluyendo 26 del chat template fijo) en lugar de truncarlos; también se prohíben los marcadores de imagen reservados.
- Idiomas limitados a inglés y coreano; no hay evidencia de cobertura en castellano.
- Cada imagen de una ejecución comparte `--size`; no se pueden mezclar resoluciones dentro de un mismo run.
- La CLI nunca sobrescribe uncompressed fichero y requiere un sistema de ficheros con hard links.
- El modo `--mock` no valida precisión del modelo, memoria de dispositivo ni velocidad: genera un patrón de ruido, no una imagen.
- Requiere firmware y TTNN versión fija (19.17.1 y 0.82.0); no se documenta compatibilidad con otras versiones.
- La descarga inicial de 53 GB y la verificación de hashes pueden tardar hasta 70 minutos en conexiones lentas.
- No se han publicado datos de sesgo, seguridad ni filtrado de contenido en la información disponible.
- En caso de error de dispositivo, la recomendación es detener la ejecución y revisar los logs del driver y del runtime antes de reintentar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Siro0202/ming-image-p150a
- Modelo base Ming-Image-0.2-Design: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
