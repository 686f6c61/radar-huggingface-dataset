# zenlm/zen-medical

## Resumen

zenlm/zen-medical es un preset de dominio de 8B parámetros publicado por zenlm, co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, orientado a terminología biomédica y revisión de texto de investigación. Se distribuye como repositorio de la familia Zen LM con empaquetado "shared-weight domain preset": comparte los mismos pesos base de 8B con otros seis repositorios de la familia (zen-pro, zen-finance, zen-legal, zen-multilingual, zen-sql y zen-translate), por lo que no es un modelo entrenado de forma independiente.

La arquitectura subyacente es Qwen3 (según los tags del Hub), con aproximadamente 8.190.735.360 parámetros totales y formato safetensors de 16,4 GB en el repositorio. La licencia Apache-2.0 y la compatibilidad con transformers y text-generation-inference lo hacen directamente desplegable en entornos de desarrollo e investigación.

Su relevancia radica en ofrecer un punto de partida ligero (8B) para tareas clínicas y de literatura biomédica dentro de un ecosistema coherente de presets, aunque la advertencia explícita del autor sobre pesos compartidos debe tenerse muy en cuenta al evaluar su especialización real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, según tag `qwen3`) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se base en la arquitectura Qwen3, según la etiqueta de arquitectura del Hub, con 8.190.735.360 parámetros totales. No se especifica en la información disponible si es un transformer denso o si incorpora componentes adicionales; la model card no detalla número de capas, cabezas de atención ni tamaño de contexto.

Un punto crítico del entrenamiento es la advertencia de "shared-weight domain preset": zenlm/zen-medical comparte los pesos base de 8B con otros seis repositorios de la familia Zen LM. Esto implica que el ajuste específico para el dominio médico no está documentado como un entrenamiento independiente, y no se han publicado detalles sobre datos de entrenamiento, número de tokens, composición del corpus, RLHF/DPO ni técnicas de decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a terminología biomédica y revisión de texto de investigación.
- Capacidad de generación de texto general heredada del modelo base Qwen3 de 8B.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso en la información disponible.
- Multilingüismo: solo inglés según la model card; no se declaran otros idiomas.
- No se documentan capacidades especiales (modo de razonamiento, visión, audio) en la información disponible.

## Casos de uso

- Revisión de resúmenes de artículos científicos biomédicos: el modelo puede utilizarse como asistente para coherencia terminológica y estructura de abstracts, aprovechando su configuración de dominio médico y su tamaño de 8B separable en una GPU de consumo.
- Normalización de terminología clínica: en pipelines de extracción de entidades, el preset puede generar o reformatear términos biomédicos consistentes antes de un paso de anotación.
- Generación de borradores de documentación clínica no sensible: para textos internos de formación o material divulgativo, con revisión humana obligatoria.
- Soporte a investigadores para resumir y reescribir pasajes de literatura médica en inglés, integrándose en un flujo con un retriever sobre corpus biomédicos.
- Prototipado de asistentes de consulta orientados a estudiantes de medicina: gracias al formato safetensors y la licencia Apache-2.0, puede desplegarse localmente sin coste de licencia.
- Base para fine-tuning adicional en dominio médico: al estar bajo Apache-2.0 y con pesos safetensors compatibles con transformers, puede emplearse como punto de partida de ajustes supervisados internos, sabiendo que el modelo base es compartido con el resto de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16/FP16, aproximadamente 16-17 GB de pesos, por lo que se recomienda una GPU con al menos 24 GB para carga completa con margen. La cuantización a 8 bits reduce la huella a ~8-9 GB y a 4 bits a ~5-6 GB.
- GPU recomendadas: RTX 4090 (24 GB) o A6000/A100 40-80 GB para BF16; RTX 3090 funciona en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización, y en GPUs de 16 GB con cuantización a 4-8 bits.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (compatible según tags), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen-medical | 8,19B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face |
| zenlm/zen-pro (misma familia) | 8B (pesos compartidos) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face |
| Meditron-7B (referencia de dominio médico) | 7B | no disponible en la información aportada | no disponible | ver repositorio | Hugging Face |
| BioMistral-7B (referencia de dominio médico) | 7B | no disponible en la información aportada | no disponible | ver repositorio | Hugging Face |

## Limitaciones y advertencias

- Pesos compartidos: la propia model card advierte de que zen-medical no es un modelo especializado entrenado de forma independiente, sino un preset que comparte pesos base con seis repositorios más de la familia Zen LM. La especialización médica real es dudosa y debe validarse empíricamente.
- Riesgo de alucinación en contenido clínico: no se ha publicado evaluación de fiabilidad médica; cualquier salida debe pasar por revisión humana.
- Idioma: cobertura limitada declarada únicamente a inglés, lo que excluye usos en castellano sin ajuste adicional.
- Contexto: longitud de contexto no documentada, lo que dificulta planificar despliegues con documentos largos.
- Uso comercial: licencia Apache-2.0 permite uso comercial, pero el aviso de pesos compartidos aconseja verificar el NOTICE del repositorio.
- No apta para decisiones clínicas automáticas: sin benchmarks publicados ni documentación de alineamiento, no debe usarse en contextos donde errores médicos tengan consecuencias reales.
- Cuantizaciones y formatos alternativos: no publicados; habría que generarlos internamente (GGUF, AWQ) si se requieren para despliegues de bajo coste.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-medical
- Web del proyecto: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Medical: https://huggingface.co/collections/zenlm/zen-medical-medical-text
