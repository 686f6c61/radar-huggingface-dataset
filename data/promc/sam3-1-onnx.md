# promc/sam3.1-onnx

## Resumen

SAM 3.1 ONNX es una exportación comunitaria a formato ONNX del checkpoint multimodal de segmentación SAM 3.1 de Meta, orientada a ejecución en navegador y entornos con WebGPU. El modelo resuelve tareas de generación de máscaras y segmentación interactiva (por punto o caja) así como seguimiento de máscaras a lo largo de secuencias de vídeo, empaquetando el codificador de imagen y los decodificadores en grafos ONNX con pesos externos.

El paquete lo publica el usuario `promc` como candidato experimental, no como exportación oficial de Meta ni como runtime cualificado para producción. No se ha reentrenado ni recuantizado el modelo respecto al checkpoint original: se reorganizan y agrupan los grafos y tensores para permitir descargas selectivas según el plan de instalación elegido (FP16 o Q4F16, resolución de decodificador 1008 o 504, interactivo o tracking).

Su relevancia radica en que reduce el peso de ejecución en frío a entre 295 MB y 989 MB según el plan, frente a los aproximadamente 3,0 GB del repositorio completo, y facilita la inferencia local en navegador mediante `onnxruntime-web` y WebGPU sin necesidad de reconstruir el backbone ni de descargas por rangos HTTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (exportación ONNX de los grafos de segmentación y seguimiento de SAM 3.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 y Q4F16 (int4 con activaciones/componentes FP16); no se introduce recuantización nueva respecto al checkpoint base |
| Idiomas soportados | no disponible |
| Licencia | SAM License (licencia propia de Meta, campo `license: other`) |
| Formato de pesos | ONNX con datos externos en `onnx/weights/` (tensores almacenados por dtype, forma y SHA-256) |

## Arquitectura y entrenamiento

La arquitectura interna no se detalla en la información disponible; se hereda del checkpoint `facebook/sam3.1` de Meta, exportado a ONNX mediante la implementación `muggled_sam` de heyoeyo. No hubo reentrenamiento ni generación de pesos nuevos. Los grafos ONNX se organizan en planes independientes: `fp16-interactive-1008` (2 grafos, 942,40 MB), `fp16-interactive-504` (2 grafos, 931,06 MB), `fp16-tracking-504` (4 grafos, 988,66 MB), `q4f16-interactive-1008` (2 grafos, 295,39 MB) y `q4f16-tracking-504` (4 grafos, 349,58 MB).

Los tensores grandes se almacenan una sola vez como datos externos ONNX, referenciados por ruta relativa, offset y longitud, y deduplicados por dtype, forma y hash SHA-256. Los decodificadores Q4F16 y FP16 mantienen contratos numéricos distintos y no se sustituyen entre sí. El plan interactivo en FP16 omite las dependencias exclusivas de vídeo, mientras que el plan de tracking conserva los grafos de memoria semilla, dinámica y fija del algoritmo temporal. El manifiesto `manifest.json` es la fuente de verdad de entradas y salidas, preprocesado, requisitos de runtime y revisiones heredadas.

## Capacidades

- Segmentación interactiva por punto o caja sobre imagen, con decodificador a resolución 1008 o 504.
- Generación de máscaras, etiquetada en el pipeline como `mask-generation`.
- Segmentación de vídeo y seguimiento de máscaras a lo largo de secuencias a partir de una máscara semilla.
- Ejecución en navegador con `onnxruntime-web` y WebGPU mediante enlaces estándar de datos externos.
- Ejecución en Python con `onnxruntime` (el ejemplo fija la versión 1.30.0).
- Selección modular de planes de instalación y descarga verificada por checksums.
- No se documentan capacidades de generación de texto, razonamiento, código ni tool calling; el modelo es exclusivamente de visión y segmentación.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen en el navegador: el usuario indica un punto o una caja y el decodificador interactivo devuelve la máscara, sin servidor central y con descargas de 295 MB en Q4F16 o 942 MB en FP16 a resolución 1008.
- Seguimiento de objetos en vídeo con máscara semilla: el plan `tracking-504` mantiene memoria temporal para propagar una máscara inicial a lo largo de fotogramas, útil en análisis de secuencias o rotoscopia.
- Prototipado de pipelines de segmentación en Python: los ejemplos y el cargador del repositorio permiten validar entradas y salidas sobre imágenes locales antes de integrar el modelo en una aplicación.
- Aplicaciones web sin backend de inferencia: al distribuir los grafos como recursos estáticos con datos externos y ejecutarse en WebGPU, se elimina la dependencia de un servicio de inferencia remoto.
- Integración en flujos de etiquetado semiautomático: la segmentación por caja o punto acelera la generación de máscaras de anotación, que después pueden revisarse manualmente.
- Evaluación comparativa de cuantización: la convivencia de planes FP16 y Q4F16 permite medir compromisos de tamaño y fidelidad antes de fijar una versión en una aplicación concreta.
- Despliegue con restricciones de ancho de banda: los planes Q4F16 reducen la descarga en frío por debajo de 400 MB, adecuado para clientes con conexiones limitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye comprobaciones estructurales de ONNX, identidad de tensores y paridad en CPU con salidas sintéticas de la fuente, pero el autor aclara explícitamente que no equivalen a precisión sobre material real y que no se declaran resultados nuevos de rendimiento en WebGPU, vídeo largo, entre dispositivos ni 4K.

## Requisitos de hardware

- Descarga en frío por plan: entre 295,39 MB (`q4f16-interactive-1008`) y 988,66 MB (`fp16-tracking-504`); todo el árbol ONNX único ocupa 1298,94 MB y el repositorio completo 3,0 GB.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; depende del plan y del backend de ejecución (WebGPU o CPU).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no se especifica; el uso de Q4F16 sugiere aptitud para equipos con memoria limitada, pero no hay cifras declaradas.
- Opciones de despliegue: `onnxruntime` en Python (el ejemplo fija la versión 1.30.0) y `onnxruntime-web` con WebGPU en navegador; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Renduimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `promc/sam3.1-onnx` | no disponible | no disponible | sin benchmarks publicados | SAM License | exportación comunitaria ONNX, planes FP16 y Q4F16 |
| `facebook/sam3.1` | no disponible | no disponible | no disponible | SAM License | checkpoint oficial de Meta |
| `muggled_sam` (heyoeyo) | no disponible | no disponible | no disponible | licencia propia del proyecto | implementación en código, no fornida como pesos ONNX |

No se dispone de datos suficientes para comparar parámetros ni rendimiento con otras alternativas de segmentación.

## Limitaciones y advertencias

- Es un candidato experimental de la comunidad: el autor lo describe como no cualificado para producción y no es una exportación oficial de Meta.
- Las versiones existentes de Studio usan revisiones heredadas fijadas; el nuevo transporte cambia bytes de grafos, layouts de datos externos y huellas, por lo que los cargadores nativos y ORT requieren migración y cualificación.
- Los paquetes de características guardados antiguamente no deben reetiquetarse de forma silenciosa; los consumidores de rutas heredadas deben fijar las revisiones antiguas listadas en el manifiesto.
- Los decodificadores Q4F16 y FP16 tienen contratos numéricos distintos; no son intercambiables.
- La paridad registrada en CPU se basa en salidas sintéticas, no en precisión sobre imagen real.
- No se declaran resultados de rendimiento en WebGPU, vídeo largo, entre dispositivos ni 4K, por lo que el rendimiento real no está validado.
- La licencia SAM no es una licencia de código libre estándar; debe revisarse `LICENSE` para evaluar el uso comercial.
- Debe fijarse la revisión inmutable de 40 caracteres al instalar en remoto, y no una rama móvil.
- No se ha introducido reentrenamiento ni recuantización respecto al checkpoint base, así que las limitaciones de precisión del modelo original se mantienen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/promc/sam3.1-onnx
- Modelo base: https://huggingface.co/facebook/sam3.1
- Implementación de referencia muggled_sam: https://github.com/heyoeyo/muggled_sam
- Manifiesto de grafos y planes: https://huggingface.co/promc/sam3.1-onnx/blob/main/manifest.json
- Esquema del manifiesto: https://huggingface.co/promc/sam3.1-onnx/blob/main/manifest.schema.json
- Flujo para agentes y desarrolladores: https://huggingface.co/promc/sam3.1-onnx/blob/main/AGENTS.md
- Ejemplos ejecutables: https://huggingface.co/promc/sam3.1-onnx/blob/main/examples/README.md
- Cargador en Python: https://huggingface.co/promc/sam3.1-onnx/blob/main/examples/python/model_loader.py
- Demo en navegador: https://huggingface.co/promc/sam3.1-onnx/blob/main/examples/browser/demo.html
- Validación de integridad: https://huggingface.co/promc/sam3.1-onnx/blob/main/validation/integrity.json
- Procedencia y licencias de empaquetado: https://huggingface.co/promc/sam3.1-onnx/blob/main/validation/provenance.json
