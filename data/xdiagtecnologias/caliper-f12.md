# XdiagTecnologias/caliper-f12

## Resumen

Caliper F12 es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por XdiagTecnologias para la lectura automatizada de pantallas de ecografía obstétrica en portugués brasileño. El modelo recibe una imagen de la pantalla del ecógrafo y una pregunta en portugués, y devuelve en texto corto las medidas de biometría fetal (DBP, DOF, CA, fémur), los índices Doppler (arteria umbilical, ACM, arterias uterinas, ducto venoso), la frecuencia cardíaca fetal y el líquido amniótico.

La particularidad técnica del proyecto es que el modelo no solo lee el número impreso por la máquina, sino que, cuando ese número está tapado, mide directamente a partir de las cruces de calibración, la regla y la etiqueta corta visibles en la imagen. El adaptador ocupa 0,3 GB en el repositorio y se publica bajo licencia Apache 2.0. El autor indica que F12 es la versión anterior a la que usa actualmente (F12b).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer multimodal) |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (brasileno) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre Qwen/Qwen3.5-4B. El entrenamiento de esta versión continúa desde la época 2 y utiliza 6.226 pantallas repartidas en 14.247 ejemplos: 10.247 de Doppler, frecuencia cardíaca fetal y líquido amniótico, más 4.000 de biometría para evitar olvido catastrófico. Se entrenó durante una época con tasa de aprendizaje 5e-5, en 11,2 horas sobre una RTX 3080 Ti a 180 W.

Los datos provienen de un acervo clínico heredado de ecografía obstétrica, con el valor de referencia tomado del informe firmado. La partición se hizo por paciente, con un 10 % reservado para test y semilla fija. Para evitar atajos, en la tarea de medición se tapa la caja con el número impreso, de modo que el modelo solo ve las cruces, la regla y la etiqueta corta. No se publican pantallas, informes ni datos de pacientes.

## Capacidades

- Lectura de pantallas de ecografía obstétrica y extracción de biometría fetal: DBP, DOF, CA y fémur.
- Lectura de índices Doppler: arteria umbilical, ACM, arterias uterinas y ducto venoso.
- Lectura de frecuencia cardíaca fetal y líquido amniótico.
- Medición directa desde las cruces de calibración cuando el número impreso está cubierto.
- Respuesta en texto corto con unidades (mm, cm/s, bpm) por estructura.
- Comprensión de instrucciones en portugués brasileño.
- Capacidad multimodal de visión heredada del modelo base Qwen/Qwen3.5-4B.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento en la información disponible.

## Casos de uso

- Preinforme obstétrico asistido: el modelo lee la pantalla del ecógrafo y devuelve las medidas de biometría y Doppler en texto estructurado, que el médico revisa antes de firmar el informe. Es adecuado porque reduce la transcripción manual de valores.
- Medición de respaldo cuando el número impreso está tapado: en pantallas donde la caja del valor está cubierta, el modelo mide desde las cruces y la regla, lo que permite recuperar la medida sin acceso al valor original.
- Control de calidad retrospectivo: procesar un lote de pantallas de un acervo clínico y comparar las medidas extraídas con las del informe firmado para detectar discrepancias.
- Docencia y formación: generar preinformes a partir de pantallas de casos reales para que residentes comparen su lectura con la del modelo.
- Investigación en obstetricia: extraer variables biométricas y Doppler de series de ecografías para estudios poblacionales, siempre con revisión médica.
- Integración en flujos de triaje: clasificar pantallas con valores fuera de rango (por ejemplo, Doppler alterado o líquido amniótico anómalo) para priorizar la revisión del especialista.
- Soporte a la transcripción en portugués: convertir la información visual de la pantalla en texto en portugués brasileño para su incorporación a sistemas de historia clínica.

## Benchmarks y rendimiento

| Version | Fecha | Estado | Resultado |
|---|---|---|---|
| Epoca 1 | 2026-12-07 | Anterior | Lectura resuelta (100 % hasta 2 mm); medicion DBP 2,24 mm, CA 8,02 mm, femur 2,21 mm |
| Epoca 2 | 2026-12-08 | Anterior | Medicion CA 5,72 mm y DOF 2,35 mm; edad gestacional 84 % en test de 414 exames |
| F12 | 2026-12-09 | Version publicada | Lectura de Doppler, FC y liquido casi sin error; la CA medida empeora |
| F12b | No disponible | Version en uso | Medicion DBP 1,67 mm, DOF 2,04 mm, femur 1,44 mm, CA 6,21 mm; edad gestacional 94 % en test de 414 exames |

Para la versión F12 publicada, el autor indica que la CA medida empeora respecto a la época 2, con un error medio de 6,97 mm, y que la medición de líquido amniótico tiene un error medio de 0,76 cm en el índice de líquido amniótico (ILA), sin precisión de informe clínico.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Qwen/Qwen3.5-4B requiere memoria adicional para inferencia multimodal.
- VRAM estimada: no disponible en la información proporcionada; para un modelo de 4B en precisión completa se sitúa en el entorno de 8-10 GB, y menos con cuantización, pero el dato no está confirmado por el autor.
- GPU recomendadas: no disponible; el autor entrenó el adaptador en una RTX 3080 Ti a 180 W, lo que sugiere que la inferencia cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3080 Ti o superiores; no confirmado para modelos inferiores.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT sobre Qwen, se desplegaría con frameworks compatibles con PEFT y safetensors (por ejemplo, transformers con PEFT), aunque el autor no documenta opciones concretas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un adaptador especializado en ecografía obstétrica en portugués y no se han encontrado alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- La medición de la circunferencia abdominal (CA) empeora respecto a la época 2, con un error medio de 6,97 mm.
- La medición de líquido amniótico no alcanza precisión de informe clínico (ILA con 0,76 cm de error medio).
- No hay revisión caso por caso por parte de un médico.
- Es un modelo de investigación: no sustituye el examen ni el informe del médico.
- El entrenamiento se basa en un acervo clínico heredado; no se publican pantallas, informes ni datos de pacientes, lo que limita la reproducibilidad.
- El modelo está orientado a portugués brasileño y a pantallas de ecografía obstétrica; no se documenta su comportamiento en otros idiomas o dominios.
- Riesgo de alucinación en la lectura de valores no presente en la información; el autor no reporta tasas de error de lectura para todos los parámetros.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia Apache 2.0, por lo que se deben respetar ambas.
- No se documentan sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/XdiagTecnologias/caliper-f12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
