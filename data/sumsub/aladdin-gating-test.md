# Sumsub/aladdin-gating-test

## Resumen

Sumsub/aladdin-gating-test es un modelo de la familia de generación de imágenes por difusión, desarrollado por Sumsub y publicado en Hugging Face bajo acceso restringido (gated). Se trata de un fine-tune de black-forest-labs/FLUX.1-Krea-dev, según indican las etiquetas del repositorio, orientado a tareas de face-swapping con fines de investigación. El identificador del repositorio ("gating-test") sugiere que la publicación sirve como prueba del mecanismo de control de acceso de Hugging Face más que como un lanzamiento de modelo listo para producción.

El modelo no incluye pipeline declarado ni idiomas soportados en la información disponible, y no registra descargas ni likes en el momento de la consulta. Su relevancia es limitada fuera del contexto de evaluación de flujos de acceso restringido y de investigación sobre manipulación facial, un área con implicaciones éticas y regulatorias importantes. La licencia es "other" (aladdin-license), lo que exige revisar los términos específicos antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (fine-tune de FLUX.1-Krea-dev); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | aladdin-license (etiqueta "license:other") |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un fine-tune de black-forest-labs/FLUX.1-Krea-dev, un modelo de difusión para generación de imágenes. La información proporcionada no detalla la arquitectura interna (diT, bloques de atención, número de parámetros) ni el proceso de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si se emplearon técnicas de ajuste como LoRA, full fine-tuning o RLHF/DPO. Tampoco se especifica la resolución de entrenamiento ni el número de pasos de difusión.

La etiqueta "face-swapping" indica que el ajuste se orienta a la sustitución de rostros en imágenes, y la etiqueta "research-only" restringe su uso a investigación. No hay información sobre innovaciones técnicas destacables, como decodificación especulativa o atención lineal, en los datos disponibles.

## Capacidades

- Generación y edición de imágenes mediante difusión, heredada del modelo base FLUX.1-Krea-dev.
- Face-swapping: sustitución de rostros en imágenes, según la etiqueta del repositorio.
- Uso declarado exclusivamente para investigación ("research-only").
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre detección de deepfakes: el modelo puede emplearse como generador controlado para construir datasets de imágenes manipuladas y entrenar o evaluar detectores de face-swapping.
- Evaluación de sistemas de verificación de identidad: Sumsub opera en verificación KYC; este modelo puede servir para probar la robustez de sus propios sistemas frente a ataques de sustitución facial en un entorno de laboratorio.
- Pruebas de mecanismos de acceso restringido en Hugging Face: el nombre "gating-test" sugiere su uso para validar flujos de aceptación de condiciones y control de acceso en repositorios gated.
- Estudio académico de sesgos en modelos de difusión: al derivar de FLUX.1-Krea-dev, permite analizar cómo el fine-tuning afecta a la representación de rostros en distintos grupos demográficos.
- Auditoría de licencias y cumplimiento: útil como caso práctico para revisar cómo se aplican licencias "other" y restricciones research-only en la práctica.
- Benchmarking de calidad de face-swapping: comparar la fidelidad de la sustitución facial frente a otras técnicas en condiciones controladas de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al derivar de FLUX.1-Krea-dev, se espera un requisito propio de modelos de difusión de gran tamaño, pero no se confirma en los datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se declara pipeline ni formato de pesos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumsub/aladdin-gating-test | Difusión (fine-tune FLUX.1-Krea-dev) | no disponible | no aplica | aladdin-license (other) | Gated, 0 descargas |
| black-forest-labs/FLUX.1-Krea-dev | Difusión | no disponible | no aplica | no disponible en esta ficha | Público en Hugging Face |
| Alternativas de face-swapping open source | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un fine-tune de un modelo de difusión, es probable que herede sesgos del modelo base, pero no se documenta.
- Riesgo de alucinación: no aplica en el sentido de texto, pero existe riesgo de artefactos visuales y sustituciones faciales irreales.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); no se declaran idiomas.
- Restricciones de licencia: licencia "other" (aladdin-license) y etiqueta "research-only"; el uso comercial requiere revisar los términos y, probablemente, autorización expresa.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Caveat para producción: el nombre "gating-test" y la ausencia de pipeline, descargas y documentación sugieren que no es un modelo destinado a producción.
- Riesgo ético y legal: el face-swapping sin consentimiento puede infringir normativas de protección de datos y de identidad; su uso debe limitarse a investigación autorizada.

## Enlaces

- Hugging Face: https://huggingface.co/Sumsub/aladdin-gating-test
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev
- Paper referenciado (arXiv:2610.37503): https://arxiv.org/abs/2610.37503
