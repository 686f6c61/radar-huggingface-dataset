# vj2212/glomerular-reporting

## Resumen

`vj2212/glomerular-reporting` es un paquete de checkpoints de investigación asociados al estudio *Benchmarking Foundation Models for Ontology-Guided Glomerular Reporting in Kidney Transplant Biopsies*. No es un modelo generativo único, sino un conjunto de artefactos (clasificadores lineales, cabezas de detección y sondas de fusión temprana) que operan sobre características extraídas por modelos fundacionales de patología computacional, como DINOv3 ViT-S/16, ConvNeXt-Base, UNI2-h, CONCH, CONCH-Z y GloPath.

El objetivo del pipeline es detectar glomérulos en biopsias renales de trasplante y generar informes estructurados guiados por una ontología congelada (JSON), cubriendo tres tinciones histológicas: H&E, PAS y Jones. La relevancia radica en que documenta un flujo reproducible de evaluación de modelos fundacionales en patología renal, con verificación de reproducibilidad (5.022 de 5.100 decisiones binarias coincidentes en la repetición del estudio).

El repositorio ocupa 0,5 GB y contiene pesos en formatos `.npz`, `.pt`, `.safetensors` y un archivo `.tar.gz` con 15 modelos reentrenados (cinco folds por tres tinciones). La licencia del conjunto no está declarada de forma explícita; cada componente remite a las condiciones de su modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: clasificador lineal sobre features DINOv3 ViT-S/16, detector ConvNeXt-Base con FPN y cabezas de propuesta, cabeza clasificadora de dos etapas sobre UNI2-h, sondas de fusión temprana |
| Parametros totales | No disponible (depende del backbone; el repo pesa 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los tensores se distribuyen en FP32 y formatos nativos de PyTorch/NumPy |
| Idiomas soportados | No aplica (entrada de imagen histopatológica; el informe se genera con Qwen3.5-4B) |
| Licencia | No disponible a nivel de repo; componentes sujetos a licencias upstream (DINOv3, Apache 2.0 para ConvNeXt-Base, términos de Mahmood Lab para UNI2-h/CONCH) |
| Formato de pesos | `.npz`, `.pt` (state dict), `.safetensors`, `.tar.gz` |

## Arquitectura y entrenamiento

El pipeline combina varias etapas. La etapa de detección utiliza ConvNeXt-Base (`timm/convnext_base.fb_in22k_ft_in1k_384`) ampliado con una pirámide de características y cabezas de propuesta entrenadas sobre cajas de glomérulos; el resultado se exporta como `detector-stage1.pt`. La segunda etapa requiere un backbone UNI2-h ajustado (se afinan los cuatro últimos bloques transformer y la capa de normalización final) emparejado con la cabeza clasificadora `detector-stage2-head.safetensors` (seis tensores FP32). El backbone ajustado no se redistribuye por requisitos de acceso de Mahmood Lab.

Para la clasificación de hallazgos se emplean sondas de fusión temprana entrenadas sobre características de CONCH-Z, GloPath y CONCH, con 15 modelos reentrenados (cinco folds × tres tinciones: H&E, PAS y Jones). El clasificador de tejido general `foreground-general.npz` contiene coeficientes logísticos y de estandarización sobre features congeladas de DINOv3 ViT-S/16. La generación del informe textual se delega a Qwen3.5-4B. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Detección de glomérulos en imágenes de biopsias renales de trasplante (etapa 1 con propuestas de cajas).
- Clasificación de hallazgos glomerulares en tres tinciones (H&E, PAS, Jones) mediante sondas de fusión temprana.
- Clasificación de tejido general (foreground) sobre features DINOv3 ViT-S/16.
- Generación de informes estructurados guiados por una ontología congelada en JSON.
- Extracción de embeddings y predicción de hallazgos sobre cajas o recortes revisados.
- Integración con modelos fundacionales de patología: CONCH, CONCH-Z, GloPath, UNI2-h.
- Reproducibilidad verificada: la repetición del recetario del estudio coincidió en 5.022 de 5.100 decisiones binarias.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe propio; esas funciones recaen en el modelo de lenguaje Qwen3.5-4B.

## Casos de uso

- Investigación en patología computacional renal: evaluar y comparar modelos fundacionales (CONCH, CONCH-Z, GloPath, UNI2-h) sobre tareas de detección y clasificación glomerular en biopsias de trasplante.
- Reproducción de estudios: reejecutar el recetario bloqueado del estudio sobre un RTX6000 Ada o RTX3090 para validar resultados publicados.
- Detección asistida de glomérulos: usar `detector-stage1.pt` para proponer cajas candidatas sobre portaobjetos completos antes de la revisión por un patólogo renal.
- Clasificación multi-tinción: aplicar las 15 sondas reentrenadas para obtener predicciones consistentes entre H&E, PAS y Jones en un mismo caso.
- Generación de borradores de informe: combinar los hallazgos clasificados con Qwen3.5-4B y la ontología congelada para producir informes estructurados que luego revisa un patólogo.
- Extracción de características para experimentos downstream: reutilizar los embeddings de CONCH-Z o GloPath sobre recortes revisados en nuevas tareas de clasificación.
- Validación de pipelines de patología digital: verificar checksums y reproducibilidad con `SHA256SUMS` y los archivos de comparación de la repetición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la coincidencia de reproducibilidad: 5.022 de 5.100 decisiones binarias soportadas coincidieron con la ejecución final archivada del estudio al repetir el recetario con los umbrales originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El pipeline completo requiere cargar backbones como ConvNeXt-Base, UNI2-h, CONCH y Qwen3.5-4B, lo que en la práctica exige una GPU con al menos 16-24 GB para ejecución secuencial.
- GPU recomendadas: el estudio original se ejecutó en RTX3090; la repetición se realizó en RTX6000 Ada. GPUs de gama alta (A100, H100) son adecuadas para procesar portaobjetos completos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3090 o superiores, siempre que los backbones se carguen de forma secuencial.
- Opciones de despliegue: inferencia vía PyTorch desde el repositorio de código; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni modelos comparables directamente equivalentes en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vj2212/glomerular-reporting | No disponible | No aplica | No disponible | No disponible (upstream por componente) | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso restringido a investigación académica no comercial; no debe emplearse para decisiones clínicas.
- La mayoría de los borradores generados por el estudio requirieron ediciones sustanciales por parte de un patólogo renal.
- El backbone UNI2-h ajustado no se redistribuye: requiere solicitud institucional y permiso separado de Mahmood Lab, y el usuario debe entrenar su propio verificador.
- Los componentes dependen de licencias upstream (DINOv3, Apache 2.0 para ConvNeXt-Base, términos de Mahmood Lab para UNI2-h y CONCH); es obligatorio respetar la atribución y las condiciones de acceso.
- No hay licencia explícita declarada para el repositorio en su conjunto.
- El modelo no es generativo: la calidad del informe final depende de Qwen3.5-4B y de la ontología congelada.
- Riesgo de alucinación en la generación textual del informe, mitigado parcialmente por la ontología estructurada pero no eliminado.
- No se documentan sesgos conocidos ni cobertura de idiomas; la entrada es exclusivamente de imagen histopatológica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/vj2212/glomerular-reporting
- Código e instalación: https://github.com/VishalJ99/glomerular-reporting
- Guía de pesos y checksums: https://github.com/VishalJ99/glomerular-reporting/tree/main/weights
- Ontología congelada (JSON): https://github.com/VishalJ99/glomerular-reporting/blob/main/ontology/ontology_freeze_v1.json
- Inferencia (biopsy_to_report): https://github.com/VishalJ99/glomerular-reporting/blob/main/vision/biopsy_to_report.md
- Guía de entrenamiento del detector: https://github.com/VishalJ99/glomerular-reporting/blob/main/vision/detector/TRAINING.md
- Términos upstream: https://github.com/VishalJ99/glomerular-reporting/blob/main/weights/UPSTREAM.md
- Acceso a datos: https://github.com/VishalJ99/glomerular-reporting#data-access
- Verificación de la repetición: https://github.com/VishalJ99/glomerular-reporting/blob/main/weights/probe/recovery_verification.json
- Registro de experimentos: https://github.com/VishalJ99/glomerular-reporting/blob/main/experiments/registry.json
- Bloqueo de encoders: https://github.com/VishalJ99/glomerular-reporting/blob/main/vision/encoders.all.template.json
- DINOv3 ViT-S/16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- ConvNeXt-Base: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384
- UNI2-h: https://huggingface.co/MahmoodLab/UNI2-h
- CONCH: https://huggingface.co/MahmoodLab/CONCH
- CONCH-Z: https://huggingface.co/MahmoodLab/CONCH-Z
- GloPath: https://github.com/jiangnansss/Code-for-GloPath
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
