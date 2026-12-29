# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 es un modelo especializado en ciberseguridad defensiva dentro de la familia Zen 7, desarrollado por Zen LM y Hanzo AI en colaboración con Zoo Labs Foundation. Se presenta como un modelo de mezcla de expertos (MoE) de tipo Qwen4 con capacidad multimodal de entrada de imagen y texto, empaquetado en cuantización NVFP4 (FP4) y distribuido bajo licencia Apache-2.0. El paquete se etiqueta como "Cyber" y añade a su modelo base `zenlm/zen7-35b-a3b-nvfp4` un conjunto de 57 tensores fusionados orientados a tareas de seguridad.

La arquitectura declarada en la configuración Qwen4 MoE incluye 40 capas, 8 expertos enrutados por token de un total de 256, un `ple_layer_ids` con valor `[2]` y una longitud máxima de posiciones de 1.048.576. El modelo base emplea diseño gated-deltanet con atención QSA (Qwen Sparse Attention) y pesos de recurrencia adicionales en `extras/zen7_loop_weights.safetensors`. El repositorio mapea 124.267 nombres de tensor en 7 shards, con un tamaño total de ficheros de 46.902.465.996 bytes.

Es relevante ahora por su enfoque específico en ciberseguridad defensiva dentro de un MoE cuantizado a FP4 de escala media (etiqueta 35B-A3B, consistente con un MoE de ~35B parámetros totales y ~3B activos, aunque el tamaño exacto de pesos no está verificado de forma independiente). No obstante, la propia documentación del autor advierte de inconsistencias de verificación: el manifiesto de release no coincide con los checksums actuales de `config.json`, y no se ha establecido un benchmark específico para esta variante Cyber NVFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con 40 capas, gated-deltanet, QSA), multimodal imagen-texto a texto |
| Parámetros totales | No disponible (etiqueta 35B-A3B; no verificado de forma independiente) |
| Parámetros activos | No disponible (etiqueta A3B; no verificado de forma independiente) |
| Longitud de contexto | 1.048.576 posiciones (según `config.json`) |
| Tipos de cuantización | NVFP4 / FP4 (etiqueta "8-bit, modelopt") |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards + `extras/zen7_loop_weights.safetensors`) |

Especificidades adicionales: 8 expertos enrutados por token de 256; `ple_layer_ids = [2]`; 57 tensores fusionados en el paquete "Cyber"; pipeline `image-text-to-text`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE declarada en su `config.json`: un transformer de 40 capas con mezcla de expertos que enruta 8 de 256 expertos por token, combinado con atención QSA y componentes gated-deltanet. La documentación menciona además pesos de recurrencia adicionales (`extras/zen7_loop_weights.safetensors`, 24.549.824 bytes) que sugieren un componente recurrente más allá del transformer estándar. El `ple_layer_ids = [2]` indica un mecanismo de embeddings posicionales o de capa especial en la capa 2.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicó RLHF o DPO. La variante Cyber añade 57 tensores fusionados respecto al modelo base, pero no se especifica el procedimiento de especialización (fine-tuning supervisado, RL, etc.). Tampoco hay datos de innovaciones técnicas de inferencia como decodificación especulativa. La model card advierte explícitamente de que los reportes de cualificación en Metal (build MLX 8-bit) y ROCm no establecen un benchmark para esta build Cyber NVFP4.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Entrada multimodal: procesamiento conjunto de imagen y texto.
- Especialización en ciberseguridad defensiva, según el empaquetado "Cyber" y las etiquetas `cybersecurity` y `security`.
- Capacidad multilingüe limitada al inglés (`en`).
- Ventana de contexto declarada de 1.048.576 posiciones (la model card advierte de que el límite de posiciones no garantiza por sí solo calidad de recuperación a esa longitud).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking), audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Triage de alertas de seguridad: el modelo puede analizar descripciones textuales y capturas de pantalla de eventos o paneles SIEM para clasificar y resumir alertas, aprovechando su entrada imagen-texto para interpretar paneles de consola y dashboards.
- Asistencia en análisis de incidentes: con una ventana de contexto declarada de hasta 1.048.576 posiciones, puede procesar volúmenes extensos de logs y trazas para correlacionar eventos y proponer hipótesis de causa raíz, siempre que se valide la calidad de recuperación a longitudes largas.
- Explicación y documentación de configuraciones defensivas: traducir reglas, políticas de firewall o configuraciones de hardening a explicaciones claras y recomendaciones, útil en equipos con perfiles mixtos.
- Revisión de recomendaciones de parcheo y respuesta: resumir boletines de vulnerabilidades y guías de mitigación, generando planes de acción con lenguaje natural y apoyo en imágenes de referencia.
- Formación y concienciación en seguridad: generar explicaciones didácticas y ejemplos sobre ataques y defensas para equipos internos, con material visual de apoyo.
- Automatización de informes post-incidente: redactar borradores estructurados de análisis y lecciones aprendidas a partir de transcripciones y capturas, acelerando la elaboración de documentación.
- Filtrado y enriquecimiento de reportes de vulnerabilidad: procesar informes de bug bounty o tickets de seguridad para extraer entidades relevantes y priorizar por severidad, como componente de un pipeline interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona informes de cualificación en Metal y ROCm, pero indica explícitamente que ninguno establece un benchmark para esta build Cyber NVFP4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él. El tamaño total del repositorio es de 227,8 GB y los ficheros de modelo y compañeros suman 46.902.465.996 bytes.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; existe un informe de cualificación para MLX 8-bit en Metal y otro para ROCm, pero no se confirma la ejecución de esta build NVFP4 en hardware de consumo.
- Opciones de despliegue: librería `transformers`; se mencionan también builds MLX (Metal) y ROCm en los informes de cualificación. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para esta build.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no permite identificar de forma fiable modelos comparables con datos de rendimiento verificables. El modelo base de la familia (`zenlm/zen7-35b-a3b-nvfp4`) es la única referencia directa indicada, pero no se ofrecen métricas comparativas.

## Limitaciones y advertencias

- Solo soporta inglés (`en`), lo que limita su uso en entornos multilingües.
- La model card advierte de que el límite declarado de 1.048.576 posiciones no garantiza calidad de recuperación a esa longitud.
- Inconsistencia de verificación: el manifiesto de release (`v20261222-v2g-hardortho-a085`) no coincide con los checksums actuales de `config.json`, lo que impide vincular los ficheros publicados a ese sello de release.
- No existe un benchmark establecido para esta build Cyber NVFP4; los informes de Metal y ROCm mencionados no la validan.
- La certificación de formato emparejado ("paired-format certification") figura como no verificada.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada, pero al tratarse de un modelo conversacional de dominio parcial, conviene validar sus salidas en contextos de seguridad.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni necesidades de memoria.
- Licencia Apache-2.0: permisiva para uso comercial, sujeta a las condiciones estándar de la licencia; los atributos de atribución figuran en el fichero NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Checksums: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- LinkedIn de Antje Worring: https://www.linkedin.com/in/antje-worring/
- LinkedIn de Zach Kelling: https://www.linkedin.com/in/zeekay/
