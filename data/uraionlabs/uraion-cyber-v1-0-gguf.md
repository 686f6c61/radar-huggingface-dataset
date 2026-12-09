# UraionLabs/Uraion-Cyber-V1.0-GGUF

## Resumen

Uraion Cyber V1.0 es un modelo de lenguaje especializado en seguridad defensiva y trabajo agéntico, desarrollado por Uraion Labs. Se distribuye aquí en formato GGUF, cuantizado para su uso con llama.cpp, Ollama y LM Studio. El modelo base es un mixture-of-experts (MoE) de aproximadamente 35.000 millones de parámetros totales, con unos 3.000 millones activos por token, distribuidos en 256 expertos de los que se enrutan 8 por token. Su contexto alcanza los 262.144 tokens.

El modelo está orientado a tareas de ciberseguridad defensiva: detección de vulnerabilidades, auditoría de código, generación de parches y reconocimiento de código correcto cuando no existen fallos. Además incorpora capacidades de razonamiento, uso de herramientas (tool calling) y flujos agénticos de varios pasos, lo que lo hace adecuado para pipelines automatizados de análisis de seguridad.

La relevancia de esta ficha radica en que el repositorio no contiene los pesos en precisión completa, sino un conjunto amplio de cuantizaciones calibradas con importance matrix, que abarcan desde 2 bits (IQ2_XXS) hasta 8 bits (Q8_0) y BF16. Esto permite desplegar un MoE de gran tamaño en hardware de consumo, aprovechando que solo se activan unos 3.000 millones de parámetros por token.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en la familia Qwen 35B-A3B; transformer con atención y componentes DeltaNet según los tipos de cuantización |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por token (256 expertos, 8 enrutados por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_XS, Q2_K_S, Q2_K, Q2_K_M, Q2_K_L, Q2_K_XL, IQ3_XXS, IQ3_XS, Q3_K_XS, Q3_K_S, Q3_K_M, Q3_K_L, Q3_K_XL, IQ4_XS, Q4_0, Q4_K_XS, Q4_K_S, IQ4_NL, Q4_1, Q4_K_M, Q4_K_L, Q4_K_XL, Q5_K_XS, Q5_K_S, Q5_K_M, Q5_K_L, Q5_K_XL, Q6_K_XS, Q6_K_S, Q6_K, Q6_K_M, Q6_K_L, Q6_K_XL, Q8_0, Q8_K_XL y BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo es un mixture-of-experts de tipo transformer con 256 expertos, de los que se activan 8 por token, lo que da un total de aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos. La model card menciona componentes de atención y DeltaNet, que se cuantizan de forma diferenciada en las variantes dinámicas (por ejemplo, Q2_K_XL aplica Q8_0 a atención, DeltaNet y experto compartido, y Q3_K a los expertos descendentes). El contexto nativo es de 262.144 tokens.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card remite al modelo base BF16 para la metodología de evaluación completa, los resultados de seguridad en conjuntos reservados y la documentación de seguridad. Las cuantizaciones se han calibrado con una importance matrix (imatrix-Uraion-Cyber-V1.0.gguf) calculada sobre el conjunto de calibración de dominio del modelo.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think).
- Detección de vulnerabilidades y auditoría de código (code-audit).
- Generación de parches (patch-generation) y reconocimiento de código correcto sin fallos.
- Seguridad defensiva y AppSec: análisis orientado a infosec.
- Uso de herramientas y funciones (tool calling / function calling).
- Flujos agénticos de varios pasos (agentic, multi-step reasoning).
- Capacidades de programación general (code, coding).
- Soporte multilingüe limitado al inglés.
- Compatible con endpoints y con entornos locales (llama.cpp, Ollama, LM Studio, Apple Silicon/Metal).

## Casos de uso

- Auditoría de código en CI/CD: el modelo puede analizar diffs y repositorios para detectar patrones de vulnerabilidad, apoyándose en su contexto de 262.144 tokens para abarcar ficheros y módulos completos en una sola pasada.
- Generación de parches de seguridad: dado un fallo identificado, el modelo propone el parche correspondiente; su modo de razonamiento permite justificar el cambio y verificar que no introduce regresiones.
- Triaje de hallazgos de SAST/DAST: integrado mediante tool calling, puede recibir alertas de escáneres, priorizarlas y descartar falsos positivos con explicaciones técnicas.
- Asistente local de seguridad para equipos pequeños: al ejecutarse con llama.cpp u Ollama en hardware de consumo (a partir de 12-16 GB con IQ2_M), permite mantener el código sensible dentro de la infraestructura propia.
- Revisión de pull requests: como agente multi-paso, puede inspeccionar el cambio, consultar documentación o tests y emitir un informe de riesgo antes del merge.
- Formación y concienciación: genera explicaciones de vulnerabilidades y ejemplos de código vulnerable versus corregido para materiales internos de AppSec.
- Automatización de respuesta a incidentes: con contexto largo puede procesar logs y trazas extensas y resumir indicadores relevantes para el analista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al modelo base BF16 (UraionLabs/Uraion-Cyber-V1.0) para los resultados de evaluación y los datos de seguridad en conjuntos reservados.

## Requisitos de hardware

- VRAM estimada según cuantización: desde 9,50 GB (IQ2_XXS) hasta 14,21 GB (Q2_K_XL) en 2 bits; 13,62-14,98 GB en 3 bits; la escalera de 4, 5, 6 y 8 bits y BF16 requieren más memoria (la model card recomienda elegir un fichero 2-4 GB menor que la VRAM o memoria unificada disponible para dejar espacio a la caché KV).
- Guía de selección de la model card: 12-16 GB recomienda IQ2_M o Q2_K_XL; 16-20 GB recomienda IQ3_M o Q3_K_XL; 24 GB recomienda Q4_K_M o Q4_K_XL; 32 GB recomienda Q5_K_M, Q5_K_XL o Q6_K; 36-48 GB recomienda Q6_K_XL o Q8_0; 80 GB o más recomienda BF16.
- Cabe en GPU de consumo: sí, con cuantizaciones de 2 a 4 bits en tarjetas de 12-24 GB; también en Apple Silicon con memoria unificada y Metal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y entornos compatibles con endpoints; el repositorio incluye la importance matrix para recalibrar.
- Latencia y throughput: no disponibles de forma numérica; la model card señala que la generación es rápida incluso con offload parcial porque solo se activan ~3B parámetros por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Uraion Cyber V1.0 (GGUF) | ~35B totales, ~3B activos | 262.144 | MIT | GGUF | Especializado en seguridad defensiva y agentes |
| Qwen3.6-35B-A3B (familia base) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors/GGUF | Modelo base de referencia citado por el autor |
| Alternativas de propósito general del mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos de benchmarks en la información proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir vulnerabilidades o parches plausibles pero incorrectos; requiere validación humana y pruebas en sandbox.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Uso comercial: la licencia MIT permite uso comercial, pero debe conservarse la atribución correspondiente.
- Seguridad: el modelo está orientado a seguridad defensiva; la model card remite al modelo base para la documentación de seguridad y las limitaciones completas.
- Despliegue: las cuantizaciones de 2 bits pueden degradar la calidad; la model card recomienda elegir el fichero dejando margen para la caché KV.
- Contexto: aunque el contexto nativo es de 262.144 tokens, el uso de ventanas muy largas incrementa la memoria necesaria para la caché KV.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0-GGUF
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0
- Familia Qwen 35B-A3B (referencia): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0-GGUF/blob/main/LICENSE
- Importance matrix: imatrix-Uraion-Cyber-V1.0.gguf (en el repositorio)
- Sitio del autor: https://www.uraionlabs.com/
