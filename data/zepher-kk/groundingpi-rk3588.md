# Zepher-kk/groundingpi-rk3588

## Resumen

GroundingPI-rk3588 es un stack de inferencia y un conjunto de pesos adaptados para ejecutar modelos de localización visual (visual grounding) sobre la placa Rockchip RK3588 con 8 GB de RAM, en concreto sobre el dispositivo LubanCat 4. El autor, Zepher-kk, publica dos perfiles ejecutables: un baseline que cuantiza el modelo original GroundingPI (Qwen3-4B en W8A8 con visión MoonViT-27) y un estudiante destilado de 3 segundos (Qwen3-1.7B en FP16 con TinyViT-11M). Ambos comparten una misma base de código C++ y una única entrada de ejecución, y solo puede correr uno a la vez por limitaciones de memoria.

El modelo resuelve la tarea de grounding visual: dada una imagen y una consulta en lenguaje natural, devuelve la caja delimitadora del objeto referido. La relevancia está en llevar esta capacidad a hardware de borde de bajo consumo mediante el runtime RKLLM 1.3.1 y RKNN 2.5.0, con latencias medidas en placa de aproximadamente 2,26 s (P50) para el estudiante y unos 7,1 s para el baseline. La arquitectura combina un codificador visual tipo ViT con un LLM de la familia Qwen3.

Es importante señalar que el perfil estudiante presenta sobreajuste severo al conjunto de entrenamiento (45/64 aciertos con IoU≥0,5) y un rendimiento nulo en el conjunto de validación dev32 (0/32), por lo que debe evaluarse como una prueba de concepto de despliegue en borde más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con codificador visual ViT + LLM decoder (Qwen3); dos perfiles: baseline (MoonViT-27 + Qwen3-4B) y student (TinyViT-11M + Qwen3-1.7B) |
| Parametros totales | Baseline: Qwen3-4B + MoonViT-27; Student: Qwen3-1.7B + TinyViT-11M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Baseline: W8A8 (LM) + FP16 (vision, 3 segmentos RKNN); Student: FP16 (LM) + FP16 (vision, 1 segmento RKNN) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (codigo y docs); pesos baseline derivados de GroundingPI con componente MoonViT bajo Kimi K3 License |
| Formato de pesos | RKLLM (lenguaje) y RKNN (vision); assets en GitHub Releases con sharding <2 GiB y SHA256SUMS |

## Arquitectura y entrenamiento

El sistema sigue un esquema de vision-language grounding: un codificador visual procesa la imagen y proyecta sus features a tokens que se inyectan en un LLM decoder que genera la caja delimitadora en un protocolo textual con etiquetas box. El baseline emplea MoonViT-27 a resolución 448² generando 256 tokens visuales, procesados en tres segmentos RKNN FP16, junto con Qwen3-4B cuantizado a W8A8. El estudiante sustituye el codificador por TinyViT-11M (pesos `tiny_vit_11m_224.dist_in22k_ft_in1k` de timm) a 384² con 144 tokens en un único segmento RKNN FP16, y el LLM por Qwen3-1.7B en FP16.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El estudiante parece ser el resultado de un proceso de destilación o ajuste sobre un subconjunto de COCO/RefCOCO (64 ejemplos de entrenamiento y un conjunto dev32), con un protocolo de 5 tokens y un projector propio. Existe además un experimento no principal de 1 segundo (TinyViT-11M + Qwen3-0.6B) que no debe considerarse un modelo utilizable: en placa RKLLM FP16 rinde 0/64 válidos por una divergencia numérica PC↔placa en la forward condicionada por imagen.

## Capacidades

- Localización visual (visual grounding): devuelve la caja delimitadora del objeto descrito por una consulta en lenguaje natural sobre una imagen.
- Generación de texto y razonamiento heredados del LLM base Qwen3 (en los perfiles correspondientes).
- Soporte de protocolo textual de grounding con etiquetas box y etiqueta none_box para rechazo (aunque el rechazo no fue entrenado en el estudiante).
- Capacidades multilingües limitadas a chino e inglés.
- Ejecución en hardware de borde RK3588 mediante runtime RKLLM/RKNN.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Asistente de accesibilidad en dispositivo: localizar objetos señalados por el usuario en una imagen capturada por la cámara del dispositivo de borde, aprovechando la latencia de ~2,3 s del perfil estudiante para respuestas interactivas sin conexión.
- Automatización de inspección visual en planta: dado un frame y una descripción ("la válvula roja"), obtener la región de interés para recorte y análisis posterior en un RK3588 embebido.
- Robótica de bajo coste: integración del grounding como etapa de percepción para seleccionar el objeto a manipular a partir de una instrucción en lenguaje natural, con el baseline de mayor calidad cuando la latencia de ~7 s sea aceptable.
- Prototipado de interfaces de búsqueda visual: construir demos de "buscar por descripción" en colecciones de imágenes locales sobre hardware de 8 GB.
- Etiquetado asistido en borde: preanotar cajas en imágenes de campo para revisión humana, siempre que se valide la precisión en el dominio concreto (el estudiante no generaliza).
- Investigación en destilación y cuantización para edge: el repositorio documenta diagnóstico de fidelidad PC↔placa y sirve como base reproducible para estudiar la brecha numérica en despliegues RKNN/RKLLM.

## Benchmarks y rendimiento

Rendimiento en placa (RK3588, 8 GB), un solo request, KV limpiada y visión recalculada en cada petición:

| Perfil | Métrica | P50 | P95 |
|---|---|---|---|
| Student (64 requests) | JPEG decode | 4,7 ms | 6,5 ms |
| Student | Letterbox + normalización | 7,9 ms | 9,3 ms |
| Student | Visión RKNN (144×2048) | 90,5 ms | 90,6 ms |
| Student | TTFT lenguaje | 1468,8 ms | 1499,7 ms |
| Student | Duración total lenguaje | 2150,0 ms | 2313,3 ms |
| Student | Total request | 2261,7 ms | 2427,6 ms |
| Baseline (1 imagen) | Visión (3 segmentos) | 3157 ms total | no disponible |
| Baseline | TTFT lenguaje | 2961 ms | no disponible |
| Baseline | Total request | ≈7,1 s | no disponible |

Precisión de grounding (IoU≥0,5):

| Perfil | Conjunto | Válidos | Aciertos | IoU medio |
|---|---|---|---|---|
| Student FP16 | Train 64 | 45/64 | 45/64 | 0,9937 (válidos) / 0,6987 (inválidos=0) |
| Student FP16 | Protocolo estricto | 0/64 | 0/64 | no disponible |
| Student FP16 | dev32 | 0/32 | 0/32 | no disponible |
| Student W8A8 | Train 64 | 9/64 | 6/64 | 0,0902 |
| Baseline W8A8 | — | no evaluado en 64 | no evaluado | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La memoria inicial es de 5,2 s para el estudiante y 20,5 s para el baseline (no contabilizada en el request).

## Requisitos de hardware

- Placa objetivo: Rockchip RK3588 con 8 GB de RAM (LubanCat 4). Ambos perfiles compiten por memoria: 4,84 GB (LM baseline) + 4,09 GB (LM student) superan los 8 GB, por lo que solo puede ejecutarse un perfil por proceso.
- Peak RSS: ≈5,5 GB para el baseline y 3,82 GB para el estudiante.
- Tamaño de pesos: baseline 4,84 GB (LM) + ~0,49 GB (visión, 3 segmentos) + 745 MB (embed); student 4,09 GB (LM) + 48 MB (visión) + 592 MB (embed).
- SDK necesarios: RKLLM 1.3.1 y RKNN 2.5.0 (cabeceras y librerías no incluidas en el repositorio).
- Despliegue: binario C++ propio construido con `scripts/build.sh`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el runtime es específico de Rockchip).
- No se proporcionan requisitos para GPU de escritorio ni se indica si cabe en GPU de consumo; el diseño está orientado exclusivamente a NPU RK3588.
- Latencia y throughput: ver tabla de benchmarks; sin concurrencia ni cola, sin caché de imagen entre peticiones y sin pruebas de estabilidad prolongada o térmicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GroundingPI-rk3588 (baseline) | Qwen3-4B + MoonViT-27 | no disponible | Sí (no evaluado en 64) | Apache-2.0 + Kimi K3 (MoonViT) | Pesos en GitHub Releases |
| GroundingPI-rk3588 (student) | Qwen3-1.7B + TinyViT-11M | no disponible | Sí (sobreajuste, dev32 0/32) | Apache-2.0 | Pesos en GitHub Releases |
| GroundingPI original (upstream) | no disponible | no disponible | Sí | Apache-2.0 (con componente Kimi) | Referenciado como upstream |
| Qwen3-1.7B / Qwen3-4B (base) | 1,7B / 4B | no disponible | No (LLM de texto) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de grounding en la información proporcionada.

## Limitaciones y advertencias

- El perfil estudiante está sobreajustado al conjunto de entrenamiento: 45/64 aciertos en train frente a 0/32 en dev32. No generaliza a imágenes nuevas.
- El protocolo estricto de generación falla en 64/64 casos: el modelo no emite la etiqueta de cierre de caja; 19/64 generan un token extra, 17 de ellos una etiqueta espuria.
- La capacidad de rechazo (etiqueta none_box) nunca se entrenó; solo se reconoce a nivel sintáctico.
- La cuantización W8A8 del estudiante es inutilizable (6/64 aciertos, IoU medio 0,0902); solo el FP16 es la precisión de entrega. No confundir con el W8A8 del baseline 4B, que sí es utilizable.
- El baseline no fue evaluado en el conjunto de 64; solo se midió velocidad y salida en una imagen.
- Sin concurrencia ni cola, sin caché de imagen entre peticiones, sin pruebas de estabilidad a largo plazo ni térmicas; visión y lenguaje no se solapan.
- Licencia: el código y docs son Apache-2.0, pero los pesos del baseline derivan de GroundingPI y el componente MoonViT está sujeto a Kimi K3 License; la redistribución del 4B convertido exige conservar esa licencia y atribución. Revisar LICENSE/NOTICE upstream antes de usar `baseline-4b-w8a8`.
- Las imágenes COCO/RefCOCO usadas para entrenamiento y diagnóstico no se distribuyen en el repositorio.
- El experimento de 1 segundo (gpi-1s) no es un modelo utilizable: 0/64 válidos en placa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a los LLM base.

## Enlaces

- Hugging Face: https://huggingface.co/Zepher-kk/groundingpi-rk3588
- Repositorio GitHub: https://github.com/zepher-kk/groundingpi-rk3588
- Pesos (GitHub Releases): `baseline-4b-w8a8` y `student-fp16-v1` en https://github.com/zepher-kk/groundingpi-rk3588/releases
- Manifest de assets: `models/manifest.json` en el repositorio
- Diagnóstico de fidelidad PC↔placa: `docs/fidelity-diagnosis/` en el repositorio
