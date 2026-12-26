# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line

## Resumen

Muse-Glimmer-1.5-30B B-Line es un paquete de cuantizaciones de precisión mixta e INT4 del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 30.000 millones de parámetros con 52 capas, ventana nativa de 1 millón de tokens y torre de visión, publicado por el usuario `nxtlvltech` bajo licencia Apache 2.0. El paquete no es un modelo nuevo: redistribuye el modelo base cuantizado en varias recetas (QAT INT4, IQ4-XS, mezclas imatrix Q8/Q6/Q4) junto con complementos opcionales de decodificación especulativa, atención dispersa para contexto de 1M y un injerto tipo engram.

El problema que resuelve es el despliegue de un modelo de 30B multimodal en GPUs Intel Arc Pro B70 (32 GB) y B60 (24 GB, también en configuraciones de 2× y 4×), usando SYCL y el motor B-Line (v1.5.0+). La cuantización reduce el peso en disco a entre 13,81 GiB (IQ4-XS) y 20,35 GiB (Mix-B22), frente a los 93,3 GB del repositorio completo, y la model card reporta cifras concretas de rendimiento: hasta 317,9 tokens/s de decodificación en 4× B70 a temperatura 1.0, 3.930 tokens/s de prefill a 32K en 2× B70 y 101,74 / 189,32 tokens/s a 1M de contexto con KVQSA.

Es relevante ahora porque combina tres piezas poco habituales en el ecosistema abierto: cuantización post-entrenamiento con preservación del QAT oficial de INT4 sin pérdida de re-cuantización, decodificación especulativa con un drafter de pesos completos (DBlaze-P8) y atención dispersa con 13 capas globales NoPE para sostener el millón de tokens en VRAM consumer/workstation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); 52 capas = 39 de ventana deslizante de 2048 + 13 globales NoPE |
| Parametros totales | 30B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens nativo (via adaptador KVQSA 13-Global opcional) |
| Tipos de cuantizacion | INT4 QAT g256 (byte-exact), int4_asym_g32, IQ4-XS, mezclas imatrix Q8_0/Q6_K/Q4_K (`Mix-A18`, 5,215 bpw) y Q8_0/Q5_K (`Mix-B22`, 6,268 bpw); visión a Q8-g128 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, repartidos en subcarpetas por GPU objetivo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parámetros con 52 capas. 39 de ellas son capas de atención local con ventana deslizante de 2.048 tokens y 13 son capas globales sin codificación posicional (NoPE), lo que permite alcanzar 1M de tokens de contexto nativo; sobre esa base el paquete ofrece un adaptador opcional `KVQSA-13Global` de 211 MiB que activa la atención dispersa para el contexto largo. El paquete también incluye una torre de visión nativa en Q8-g128 (`Vision-Q8`, 1,91 GiB), un drafter de pesos completos para decodificación especulativa (`DBlaze-P8`, 5,16 GiB) y un injerto de capa 1 (`Engram-L1-Graft-V3`, 156 MiB), todos opcionales con desactivación exacta (coste cero si no se usan).

El proceso de cuantización combina cuantización consciente del entrenamiento (QAT) de INT4 con granularidad de grupo 256, superpuesta byte a byte sobre la versión oficial de Meta, sin pérdida de re-cuantización, y recetas imatrix propias. Las mezclas de precisión se evalúan frente a BF16: `Mix-A18` reporta KL 0,00823 y 96,0 % de coincidencia top-1; `Mix-B22`, KL 0,00189, 97,8 % top-1 y 60 % de coincidencia exacta con BF16. No se dispone del detalle del corpus de entrenamiento del modelo base, del número de tokens de preentrenamiento ni de la existencia de fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text`) con torre de visión nativa Q8-g128.
- Ventana de contexto de 1M tokens mediante el adaptador opcional KVQSA 13-Global.
- Atención dispersa (`sparse-attention`) con 13 capas globales para sostener el contexto largo.
- Decodificación especulativa con drafter de pesos completos `DBlaze-P8` (flag `dflash`).
- Refuerzo de memoria/recuperación mediante injerto `Engram L1 Graft` (flag opcional).
- Despliegue cuantizado en SYCL para Intel Arc Pro B70 y B60 (1×, 2× y 4×).
- No se documentan en la información disponible el soporte de tool calling, function calling ni de razonamiento multi-paso en modo agente.

## Casos de uso

- **Análisis de documentos extensos en inglés**: el modelo puede resumir, extraer datos y responder preguntas sobre informes, contratos o manuales de cientos de miles de palabras thanks al contexto nativo de 1M tokens y al adaptador KVQSA, que mantiene 101–189 tokens/s de decodificación en 2× Arc Pro B70.
- **Búsqueda visual sobre capturas y escaneos**: al ser multimodal con torre de visión Q8, permite preguntar por el contenido de capturas de pantalla, diagramas o páginas escaneadas en inglés sin pasar por un pipeline OCR separado.
- **Inferencia on-prem de bajo coste en GPUs Intel**: el paquete IQ4-XS (13,81 GiB) permite desplegar un modelo de 30B en una única Arc Pro B60 de 24 GB, dejando margen de VRAM para la caché KV en contextos largos, útil en entornos con hardware Intel y requisitos de datos locales.
- **Generación de texto a gran volumen con decodificación especulativa**: con `DBlaze-P8` activo en 1×, 2× o 4× B70, el sistema alcanza 164–170, 243–249 y 317,9 tokens/s respectivamente a temperatura 1.0, lo que reduce coste por token en tareas de resumen y clasificación masiva.
- **Procesamiento de corpus jurídico o regulatorio anglosajón**: un despacho o equipo de cumplimiento puede cargar documentos completos en la ventana de 1M y hacer extracciones cruzadas entre normativas sin trocear en fragmentos.
- **Prellenado masivo de metadatos**: los 3.930 tokens/s de prefill a 32K en 2× B70 permiten ingestas rápidas de lotes de entrada multimodal antes de generar salidas cortas, por ejemplo para etiquetado de imágenes o catalogación.
- **Punto de partida para ajuste fino y despliegue multiusuario**: las mezclas de alta fidelidad `Mix-A18` y `Mix-B22` conservan el comportamiento de BF16 (94,8 % y 97,8 % top-1), lo que permite usar el pack como base cuantizada de referencia en entornos con hardware limitado antes de pasar a producción en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de rendimiento de inferencia y fidelidad de la cuantización del pack:

| Metrica | Valor | Configuracion |
|---|---|---|
| Decodificacion, T=1.0 | 164–170 tok/s | 1× Arc Pro B70 (32 GB), W4-g32 + QAT-g256 |
| Decodificacion, T=1.0 | 243–249 tok/s | 2× Arc Pro B70 |
| Decodificacion, T=1.0 | 317,9 tok/s | 4× Arc Pro B70 |
| Prefill 32K | 3.930 tok/s | 2× Arc Pro B70 |
| Decodificacion a 1M de contexto | 101,74 / 189,32 tok/s | Con adaptador KVQSA 13-Global |
| Fidelidad Mix-A18 vs BF16 | KL 0,00823; 96,0 % top-1 | Mezcla Q8_0/Q6_K/Q4_K, 5,215 bpw |
| Fidelidad Mix-B22 vs BF16 | KL 0,00189; 97,8 % top-1; 60 % coincidencia exacta | Mezcla Q8_0/Q5_K, 6,268 bpw |
| Perdida por re-cuantizacion QAT | 0 | Overlay INT4 QAT g256 byte-exact |

## Requisitos de hardware

- **VRAM estimada para inferencia**: 13,81 GiB de pesos en IQ4-XS (pensado para 16 GB+ de VRAM), 15,03 GiB en W4-g32, 16,94 GiB en Mix-A18 y 20,35 GiB en Mix-B22; hay que sumar la caché KV, que se reduce mediante las 39 capas de ventana deslizante y el adaptador KVQSA.
- **GPU recomendadas**: Intel Arc Pro B70 (32 GB) en 1×, 2× y 4×; Intel Arc Pro B60 (24 GB). No se documenta soporte para NVIDIA, AMD ni Apple en esta información.
- **¿Cabe en GPU consumer?**: no se indica soporte para GPUs consumer (Arc B580, RTX 4090). El pack está limitado a las GPUs profesionales Arc Pro B60/B70 con el motor B-Line v1.5.0+/v1.5.1+.
- **Opciones de despliegue**: exclusivamente el motor B-Line vía SYCL; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Complementos y coste**: DBlaze-P8 5,16 GiB (drafting), Vision-Q8 1,91 GiB, KVQSA 211 MiB, Engram L1 Graft 156 MiB; todos opcionales con sobrecoste cero si se omiten.
- **Latencia y throughput**: 164–170 / 243–249 / 317,9 tok/s en decodificación (1×, 2×, 4× B70); 3.930 tok/s de prefill a 32K en 2× B70; 101,74–189,32 tok/s a 1M de contexto con KVQSA.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables de la misma categoría (30B multimodal con contexto de 1M y licencia permisiva). A título de referencia del propio paquete, estas son las variantes disponibles:

| Variante del pack | Tamano en disco | Precisión | Uso recomendado |
|---|---|---|---|
| IQ4-XS | 13,81 GiB | 4 bits compacto | 1× Arc Pro B60 (24 GB), máximo margen KV |
| W4-g32 | 15,03 GiB | int4 asym g32 | 1×/2×/4× B70 sin overlay QAT |
| W4-g32 + QAT-g256 | 15,03 + 13,38 GiB | INT4 QAT oficial sin re-cuantización | Configuración más rápida |
| Mix-A18 | 16,94 GiB | Q8_0/Q6_K/Q4_K (5,215 bpw) | Equilibrio precisión/velocidad |
| Mix-B22 | 20,35 GiB | Q8_0/Q5_K (6,268 bpw) | Máxima fidelidad densa |

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas, y el prompt debe formularse en inglés.
- **Hardware**: no se menciona compatibilidad con CUDA, ROCm ni Metal; el despliegue depende de SYCL y del motor B-Line, lo que excluye las GPUs más comunes en entornos Linux de NVIDIA.
- **Licencia y restricciones**: la licencia es Apache 2.0, permisiva para uso comercial, pero la distribución y el entrenamiento del modelo base dependen de los términos de `meta-models/Muse-Glimmer-1.5-30B`; conviene verificar la licencia original antes de producción, ya que la model card solo enlaza al modelo base.
- **Advertencia sobre cuantización**: los resultados de fidelidad (KL 0,00823 en Mix-A18, KL 0,00189 en Mix-B22) son sobre el propio paquete; cuantizaciones de 4 bits pueden degradar tareas de razonamiento y matemáticas más que las pruebas generales indican.
- **Riesgo de alucinación**: no hay datos de benchmarks de razonamiento ni de evaluación de alucinaciones en la información disponible; el uso en dominios críticos requiere validación humana.
- **Estado del repositorio**: el paquete tiene 42 descargas y 1 like y se creó el 23 de diciembre de 2026, lo que indica adopción muy temprana y poca validación comunitaria.
- **Dependencias**: los complementos (drafting, KVQSA, visión, engram) requieren flags y versiones concretas del motor B-Line (v1.5.0+/v1.5.1+); mezclar versiones puede invalidar las pruebas de rendimiento reportadas.
- **Sin datos de entrenamiento**: no se documenta el corpus del modelo base ni su alineación (RLHF/DPO), lo que impide evaluar sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor B-Line (GitHub): https://github.com/nxtlvlyt/b-line
- Carpeta W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/W4-g32
- Carpeta QAT-g256: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/QAT-g256
- Carpeta Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/Mix-A18
- Carpeta Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/Mix-B22
- Carpeta IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/IQ4-XS
- Complemento DBlaze-P8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/DBlaze-P8
- Complemento KVQSA-13Global: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/KVQSA-13Global
- Complemento Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/Vision-Q8
- Complemento Engram-L1-Graft-V3: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main/Engram-L1-Graft-V3
- Árbol completo del repositorio: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line/tree/main
