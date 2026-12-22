# Orion-zhen/NemoChonk-Nano-95B-A7B-Uncensored-Gufo-GGUF

## Resumen

NemoChonk Nano 95B-A7B Uncensored GGUF for Gufo es una conversión a formato GGUF del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez derivado del modelo Mistral NemoChonk Nano 95B-A7B Preview. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token (según la nomenclatura A7B), empaquetado específicamente para el runtime Gufo con cuantización mixta Q8_0 y MXFP4. El modelo conserva capacidad multimodal image-text-to-text mediante un proyector de visión separado (mmproj en BF16) y soporta decodificación especulativa con un modelo borrador MTP (multi-token prediction) opcional.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un MoE de gran tamaño con activación reducida (lo que abarata la inferencia), una variante "uncensored" que reduce los rechazos del modelo base, y un formato de pesos optimizado para hardware consumer de gama alta (el autor reporta pruebas en AMD gfx1151, es decir, iGPU Strix Halo). El repo ocupa 60,3 GB e incluye el modelo principal (49,72 GiB), el borrador MTP (3,29 GiB) y el proyector de visión (3,14 GiB).

Es importante señalar que esta es una conversión de terceros (Orion-zhen), no un modelo entrenado desde cero: las capacidades reales dependen del checkpoint original de Mistral y de las modificaciones de OpenUncensored, cuyo método no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (según nomenclatura A7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 4096`, pero es un parámetro de ejecución, no la ventana máxima del modelo) |
| Tipos de cuantizacion | Q8_0 (matrices densas), MXFP4 (expertos enrutados, repack sin recuantizar), F32 (tensores auxiliares); mmproj en BF16/F32; MTP en Q8_0/MXFP4/F32 |
| Idiomas soportados | No disponibles (la model card menciona una prueba con prompt en chino, sin lista oficial) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con condiciones de licencia comercial) |
| Formato de pesos | GGUF (runtime Gufo); modelo base en Safetensors |

Composición de tensores del modelo principal: 394 tensores Q8_0, 56 tensores MXFP4 y 598 tensores F32.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 95B parámetros totales y aproximadamente 7B activos, lo que permite un coste de cómputo por token comparable a un modelo denso de ~7B pese al tamaño total del checkpoint. La conversión a GGUF cuantiza las matrices densas desde BF16 con la implementación de referencia Q8_0 de ggml y reempaqueta los expertos enrutados que ya estaban en MXFP4 sin recuantizarlos, preservando así la precisión original de esa parte del modelo. El tokenizador se verificó contra el `tekken.json` del modelo fuente (tokenizador Tekken de Mistral).

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que OpenUncensored modificó el modelo para reducir rechazos y remite a la model card upstream para el método y sus limitaciones; en la información disponible no se detalla cuántos tensores se editaron ni cómo (la conversión menciona "72 tensores de pesos editados" que difieren de la referencia Preview tras la cuantización, pero no describe la edición en sí). Como innovaciones técnicas destacables, el paquete incluye un modelo borrador MTP para decodificación especulativa y un proyector de visión separado para entradas de imagen.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento y matemáticas: capacidades esperadas por herencia del modelo base, sin datos cuantitativos disponibles.
- Generación de código: no documentada explícitamente en la información disponible.
- Visión: soporte image-text-to-text mediante el archivo `mmproj-...-BF16.gguf`; el autor realizó una prueba básica de reconocimiento de imagen.
- Decodificación especulativa con MTP: el borrador `mtp-...-Q8_0.gguf` acelera la generación activando `--speculative mtp`.
- Multilingüe: no hay lista oficial de idiomas; se menciona una prueba con prompt en chino.
- Modo "uncensored": reducción de rechazos respecto al modelo base, sin garantías formales.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.

## Casos de uso

- Inferencia local en hardware de gama alta con iGPU o GPU consumer: al ser un MoE A7B, el coste por token es bajo y el modelo puede ejecutarse en equipos con suficiente memoria unificada o VRAM (el autor lo probó en AMD gfx1151), útil para prototipado y uso personal sin depender de la nube.
- Asistentes conversacionales con entrada de imagen: el proyector mmproj permite describir capturas, diagramas o fotos dentro de un chat multi-turno; adecuado para herramientas de accesibilidad o análisis rápido de imágenes.
- Generación acelerada en producción con decodificación especulativa: el borrador MTP reduce la latencia de generación token a token, interesante para servicios de chat interactivo donde la latencia percibida es crítica.
- Investigación sobre alineación y rechazos: la variante uncensored permite estudiar el comportamiento de un modelo grande con menor tasa de negativas, útil para analizar sesgos de seguridad y calibrar filtros propios.
- Evaluación de cuantizaciones mixtas Q8_0/MXFP4: el paquete sirve como referencia para medir el impacto de mantener MXFP4 en los expertos frente a recuantizar todo a Q8_0 o Q4.
- Despliegue en pipelines de visión-lenguaje internos: con los tres archivos (modelo, MTP, mmproj) se puede montar un servicio de captioning o VQA sobre documentos e imágenes propias, siempre que la licencia lo permita.
- Benchmarking de runtimes GGUF: la conversión incluye checksums SHA256 y verificación de tipos/formas de tensores, lo que facilita usarla como caso de prueba para validar cargadores GGUF alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo (smoke tests) en AMD gfx1151 con un prompt de texto en chino y una tarea simple de reconocimiento de imagen, y advierte explícitamente de que no son benchmarks de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo principal ocupa 49,72 GiB en disco; en memoria, con Q8_0/MXFP4 y tensores F32, se espera un consumo cercano a esa cifra más overhead de contexto KV. El MTP añade 3,29 GiB y el proyector de visión 3,14 GiB. Estimación práctica: ~55-60 GB de memoria total para texto con MTP, y ~60-65 GB con visión.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, encaja en GPUs con 64-80 GB (A100 80GB, H100, MI300X) o en sistemas de memoria unificada de gran capacidad (el autor probó AMD gfx1151, iGPU Strix Halo con memoria unificada).
- GPU consumer: no cabe en GPUs consumer con 24 GB (RTX 4090, 3090) en esta cuantización; requeriría cuantizaciones más agresivas (no publicadas en este repo) o descarga parcial a RAM/SSD.
- Opciones de despliegue: runtime Gufo (documentado en la model card, con flags `--speculative mtp`, `--mtp-model`, `--mmproj`, `-c`). No se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI; el formato GGUF podría ser compatible con otros cargadores, pero no está verificado en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP está pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Uncensored GGUF (Gufo) | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF en HF (este repo) | Cuantización Q8_0/MXFP4 para Gufo, con MTP y mmproj |
| Mistral NemoChonk Nano 95B-A7B Preview | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Safetensors en HF (mistralai) | Modelo base oficial, sin modificación uncensored |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Safetensors en HF | Variante con rechazos reducidos; base de esta conversión |
| Unsloth NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF en HF | GGUF de referencia usado para layouts y metadatos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: riesgo esperable en un modelo de este tipo; no hay evaluaciones publicadas que lo cuantifiquen.
- Modificación uncensored: la reducción de rechazos implica mayor probabilidad de generar contenido sensible o inapropiado; el método de modificación no se documenta y no hay garantías de comportamiento.
- Idiomas: no hay lista oficial; el soporte multilingüe más allá del inglés y el chino no está verificado.
- Contexto: la ventana máxima no está documentada; el ejemplo usa 4096 tokens, que no debe interpretarse como el límite del modelo.
- Licencia: Mistral 5 Ecosystem Open-Weight License incluye condiciones de licencia comercial; es obligatorio revisar `LICENSE.md` antes de uso comercial y cumplir la atribución ("2026 - Mistral").
- Compatibilidad de runtime: el paquete está pensado para Gufo; el uso en llama.cpp, vLLM u Ollama no está verificado y el formato mixto Q8_0/MXFP4 puede no ser soportado por otros cargadores.
- Hardware: el tamaño (49,72 GiB el modelo principal) excluye GPUs consumer de 24 GB en esta cuantización.
- Madurez: el repo se creó y actualizó el mismo día (2026-12-21), con 0 likes y solo pruebas de humo; no hay evidencia de validación extensa.
- Visión: el proyector mmproj solo se probó con una tarea simple de reconocimiento; la calidad en tareas complejas de visión no está evaluada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Orion-zhen/NemoChonk-Nano-95B-A7B-Uncensored-Gufo-GGUF
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de referencia (Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Cargador NemoChonk de Gufo (código): https://github.com/gufo-org/gufo/blob/e87582a39/src/models/nemochonk_nano/nemochonk_weights.cpp
