# Snapkitty/pax-coder

## Resumen

PAX-Coder es un repositorio institucional publicado en Hugging Face por el usuario Snapkitty, construido sobre el modelo base `deepseek-ai/deepseek-coder-7b-instruct-v1.5`. No se trata de un modelo entrenado desde cero, sino de un proyecto de ajuste fino (fine-tuning) orientado a la generación de kernels GPU con pruebas formales asociadas, con soporte declarado para CUDA/PTX en arquitecturas NVIDIA Ampere `sm_86` (RTX 3080 como objetivo principal) y módulos de prueba en Lean 4.

El proyecto se presenta como un sistema comercialmente restringido: el acceso al repositorio y su uso en producción requieren autorización criptográfica obtenida mediante contacto, aprobación y acuerdo comercial, con precios que van desde 250-500 USD por nodo individual hasta 50.000-150.000+ USD anuales en la modalidad Enterprise. Esta estructura de licencia (`snapkitty-tri-license`) es inusual en el ecosistema de modelos abiertos y condiciona fuertemente su adopción.

La información técnica disponible es escasa: la model card se centra en el mecanismo de control de acceso y en la política de licencia, y no aporta detalles sobre el proceso de entrenamiento, los datos utilizados ni los resultados de evaluación. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y su pipeline declarado es text-generation.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de deepseek-coder-7b-instruct-v1.5) |
| Parámetros totales | 7.000 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | snapkitty-tri-license (licencia propietaria con autorización comercial) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la del modelo base DeepSeek-Coder-7B-Instruct v1.5, un transformer decoder-only de 7.000 millones de parámetros. La model card no documenta cambios arquitectónicos propios del proyecto PAX-Coder; el repositorio se describe como un conjunto de módulos de prueba en Lean 4, plantillas de kernels CUDA/PTX, especificaciones funcionales en Futhark, un exportador de datos de entrenamiento, scripts de fine-tuning, materiales de demostración y un backend de política de licencia.

No se especifica el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se aplicaron técnicas de RLHF o DPO. El proyecto declara un estándar institucional según el cual el código GPU generado no constituye evidencia de producción hasta que existan y se verifiquen la prueba formal correspondiente, la especificación funcional, el objetivo de hardware y los artefactos de validación en tiempo de ejecución. No hay información pública sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código, con orientación declarada a kernels CUDA/PTX para NVIDIA Ampere `sm_86`.
- Generación de código Python y material criptográfico, según las etiquetas del repositorio.
- Integración con un flujo de verificación formal basado en Lean 4 y especificaciones Futhark.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de kernels CUDA para RTX 3080: el modelo se orienta a producir plantillas de kernels para arquitectura `sm_86`, acompañadas de especificaciones funcionales en Futhark que permitan validar el comportamiento esperado antes de desplegar en producción.
- Verificación formal de código GPU: combinado con los módulos Lean 4 del repositorio, puede emplearse para generar código que luego se someta a comprobación de pruebas formales, siguiendo el estándar de "proof-carrying code" del proyecto.
- Prototipado de operaciones criptográficas en Python: las etiquetas del repositorio incluyen criptografía, por lo que el modelo puede asistir en la escritura de rutinas de firma y verificación (Ed25519) empleadas en el propio mecanismo de autorización.
- Automatización de pipelines de validación: los scripts de exportación de datos y fine-tuning del repositorio permiten construir flujos internos de generación y evaluación de kernels con trazabilidad de artefactos.
- Investigación en verificación de código generado: útil para equipos que estudien la intersección entre generación de código y pruebas formales, dado el enfoque del proyecto en artefactos de validación.
- Formación interna en generación de código verificado: el material de demostración del repositorio puede servir para entrenar a equipos en el estándar de pruebas formales aplicado a kernels GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia para un transformer de 7.000 millones de parámetros, la inferencia en FP16 requiere aproximadamente 14 GB de VRAM, y en cuantización de 4 bits alrededor de 4-5 GB, aunque estos valores no están confirmados para este modelo concreto.
- GPU recomendadas: no disponibles. El proyecto menciona RTX 3080 como objetivo de ingeniería para los kernels generados, no necesariamente para la inferencia del modelo.
- Cabe en GPU de consumo: no confirmado en la documentación.
- Opciones de despliegue: la librería declarada es `custom`, sin soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAX-Coder | 7.000 M | No disponible | snapkitty-tri-license (comercial restringida) | Acceso mediante autorización criptográfica |
| deepseek-ai/deepseek-coder-7b-instruct-v1.5 | 7.000 M | No disponible | Licencia DeepSeek (uso comercial permitido con condiciones) | Pública en Hugging Face |
| Modelos de código abiertos de 7B comparables | 7.000 M | Variable | Apache 2.0 / MIT en la mayoría | Públicos en Hugging Face |

La comparativa directa con alternativas de la misma categoría no está disponible en la información proporcionada, más allá del modelo base del que deriva.

## Limitaciones y advertencias

- Licencia propietaria: el uso comercial requiere autorización criptográfica y pago; el clonado del repositorio está restringido a credenciales emitidas por el proveedor.
- Sesgos conocidos: no documentados; al heredar el modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; la generación de kernels GPU incorrectos es un riesgo especialmente crítico en este dominio.
- Limitaciones de idioma: solo inglés declarado.
- Limitaciones de contexto: longitud de contexto no documentada.
- Caveat de producción: el propio proyecto exige que el código generado se acompañe de pruebas formales, especificación funcional, objetivo de hardware y validación en tiempo de ejecución antes de considerarse evidencia de producción.
- Madurez: 0 descargas y 0 likes, sin benchmarks públicos ni documentación técnica detallada del proceso de entrenamiento.
- La model card está centrada en el mecanismo de control de acceso y la política comercial, no en las características técnicas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/pax-coder
- Licencia: https://huggingface.co/Snapkitty/pax-coder/blob/main/LICENSE.tri
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/pax-coder
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-7b-instruct-v1.5
- Contacto comercial: jessica@collectivekitty.com
