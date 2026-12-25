# wimmmm/Hy4.1-flash-Radiance

## Resumen

Hy4.1-flash-Radiance es una conversión cuantizada del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario wimmmm para el runtime Radiance. Se trata de un modelo de mezcla de expertos (MoE) con tablas de tokens Engram y un borrador especulativo DFly, empaquetado en un único artefacto `.rad` de 220.261.560.320 bytes (205,13 GiB) pensado para inferencia de texto y razonamiento sobre cuatro GPU AMD con ROCm.

La relevancia de esta ficha radica en que no es un modelo nuevo ni un fine-tune: es una derivación cuantizada de un release oficial de Tencent, con los expertos enrutados comprimidos a 4 bits (IQR4 y W4NL64) mientras que atención, expertos compartidos, embeddings, cabeza de salida, torre de visión y tablas Engram se conservan en precisión BF16 del release. El contexto configurado es de 1.048.576 tokens, aunque solo se han probado 200.076.

Conviene señalar de entrada que la conversión es un "bootstrap" sin calibrar (Hessian=0, sin matrices de activación), que solo se ha validado texto/razonamiento y que la imagen Docker asociada aún no está publicada en Quay. Por tanto, debe tratarse como un artefacto experimental de ingeniería más que como un sustituto listo para producción del modelo oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con tablas de tokens Engram y borrador especulativo DFly |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 configurados; 200.076 tokens probados |
| Tipos de cuantización | IQR4 (trellis IQR-V4, `tcq_rows=128`, FWHT128) para expertos gate/up enrutados; W4NL64 con FWHT128 y codebook con planos de escala para expertos down enrutados; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other", derivada de Apache 2.0 pero no MIT ni Apache 2.0) |
| Formato de pesos | `.rad` (formato nativo de Radiance) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent que incorpora tablas de tokens Engram y un borrador especulativo DFly para decodificación especulativa. La conversión de wimmmm no modifica el comportamiento del modelo: solo cambia la precisión y el empaquetado de los pesos. En concreto, la receta altera únicamente las matrices de los expertos enrutados: los expertos gate/up se codifican con IQR4 (trellis IQR-V4, `tcq_rows=128`, FWHT128, con runs de 128 filas que satisfacen las restricciones de layout TP4) y los expertos down con W4NL64, FWHT128 y un codebook con planos de escala, servidos sobre el brazo de activación INT8 rotado en gfx1201. Atención, expertos compartidos y densos, embeddings, cabeza de salida, parámetros especiales (incluidos los float32 del release), torre de visión y borrador DFly se conservan en la precisión del release, predominantemente BF16. Las tablas Engram, de aproximadamente 118,02 GiB, se copian sin cuantización con pérdida.

La conversión es explícitamente un "bootstrap" sin calibrar: no se aportaron Gram matrices de activación y el conversor usó Hessian=0. La palabra clave `gptq` de la receta no implica GPTQ calibrado ni precisión medida. La codificación de 4 bits describe solo los expertos enrutados, no el modelo completo, y no hay ninguna afirmación de conversión sin pérdida ni de equivalencia de generación con el runtime oficial. El artefacto incluye las constantes hash de Engram, el tokenizador y la plantilla de chat, de modo que no requiere sidecars en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento (única modalidad validada en esta conversión).
- Pesos de visión preservados y empaquetados, pero la calidad de imagen no se ha probado.
- Decodificación especulativa mediante el borrador DFly incluido, con profundidades de borrador fijas de 1 a 5 soportadas (profundidad 2 como valor por defecto probado).
- Confianza del borrador expuesta únicamente como logit bruto; no se soporta planificación adaptativa basada en confianza.
- Capacidad de contexto largo: 1.048.576 tokens configurados, con 200.076 tokens realmente probados.
- Soporte de tool calling, agentes, capacidades multilingües y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto y razonamiento sobre clústeres AMD ROCm: el artefacto está diseñado para ejecutarse en cuatro GPU AMD con el runtime Radiance 2.13.0, lo que lo hace adecuado para entornos con hardware AMD donde no se dispone de GPU NVIDIA.
- Evaluación de cuantización de expertos enrutados: útil para investigar el impacto de IQR4 y W4NL64 en un MoE grande frente al release oficial en BF16.
- Procesamiento de documentos largos: el contexto configurado de 1.048.576 tokens permite, en teoría, tareas de resumen o búsqueda sobre corpus extensos, aunque solo se han validado 200.076 tokens.
- Decodificación especulativa con DFly: el borrador incluido permite experimentar con profundidades de borrador de 1 a 5 para medir el compromiso entre velocidad y fidelidad de tokens.
- Reproducibilidad de conversiones: el artefacto incluye la receta de procedencia, el tokenizador, la plantilla de chat y las constantes Engram, lo que facilita auditar y reproducir el empaquetado.
- Investigación de referencia sobre la licencia Tencent Hy: útil para equipos que necesitan evaluar las obligaciones de la licencia antes de redistribuir derivados cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se afirma paridad de calidad con el modelo oficial ni equivalencia de generación con el runtime oficial, y que las evaluaciones del modelo base no son evaluaciones de esta cuantización. Tampoco se proporcionan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 205,13 GiB en disco; las tablas Engram suman aproximadamente 118,02 GiB en BF16, por lo que la memoria necesaria para cargar el modelo completo es muy elevada.
- GPU recomendadas: diseño dirigido a cuatro GPU AMD con ROCm; se menciona específicamente la arquitectura gfx1201 para el brazo de activación INT8 rotado.
- GPU de consumo: no disponible; el tamaño del artefacto hace inviable su carga en GPU de consumo convencionales.
- Despliegue: runtime Radiance 2.13.0 con la imagen personalizada `quay.io/wvdschel/radiance:2.13.0-hy41-dfly-e2ec056ef5cc` (subida pendiente a Quay), sobre la base oficial `docker.io/stilldeadcode/radiance@sha256:0e00ca2f8243da7e35f79df0eb0a57f76e0d1370034456f96bfada9d5ca0c328`. Solo se reemplaza el plugin `hyv4flash.so`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Radiance (esta ficha) | No disponible | 1.048.576 configurados; 200.076 probados | Sin benchmarks publicados | Tencent Hy License 1.0 | Hugging Face (0 descargas, 0 likes) |
| tencent/Hy4.1-flash (oficial) | No disponible | No disponible en esta ficha | Evaluaciones del release oficial, no aplicables a la cuantización | Tencent Hy License 1.0 | Hugging Face, release oficial |
| Otras cuantizaciones de Hy4.1-flash | No disponible | No disponible | No disponible | Tencent Hy License 1.0 | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La conversión es un bootstrap sin calibrar (Hessian=0, sin Gram matrices de activación); no hay garantía de conversión sin pérdida ni de paridad de calidad con el release oficial.
- La codificación de 4 bits aplica solo a los expertos enrutados; el modelo completo no es de 4 bits.
- Solo se ha validado texto y razonamiento; la torre de visión está preservada pero la calidad de imagen no se ha probado.
- El contexto probado (200.076 tokens) es muy inferior al configurado (1.048.576 tokens).
- La confianza del borrador DFly se expone solo como logit bruto; no se soporta planificación adaptativa.
- La imagen Docker personalizada no está publicada en Quay; la validación completa desde una máquina limpia no es posible todavía.
- La licencia Tencent Hy 1.0 no es MIT ni Apache 2.0; los derivados cuantizados están cubiertos y las empresas MaaS que superen los umbrales de ingresos o usuarios activos mensuales necesitan una licencia escrita adicional.
- Es obligatorio conservar LICENSE y NOTICE, que identifica el artefacto como conversión modificada.
- Riesgo de alucinación, sesgos conocidos y limitaciones idiomáticas: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wimmmm/Hy4.1-flash-Radiance
- Modelo base oficial: https://huggingface.co/tencent/Hy4.1-flash/tree/e08355106a4203e212bc512c809912a28d2509ff
- Licencia del release oficial: https://huggingface.co/tencent/Hy4.1-flash/blob/e08355106a4203e212bc512c809912a28d2509ff/LICENSE
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de imágenes Quay: https://quay.io/repository/wvdschel/radiance?tab=tags
- Rama del fork con soporte DFly: https://codeberg.org/fixnum/radiance/src/branch/hy41-dfly-support
- Commit completo del código fuente: https://codeberg.org/fixnum/radiance/commit/e2ec056ef5cc47d28f38f81443b1dd4d8120a894
- Dockerfile del plugin: https://codeberg.org/fixnum/radiance/src/commit/e2ec056ef5cc47d28f38f81443b1dd4d8120a894/docker/hy41-dfly.Dockerfile
- Receta de cuantización: https://huggingface.co/wimmmm/Hy4.1-flash-Radiance/blob/main/hy4.1-flash-iqr4-gu-w4nl-dn.recipe
