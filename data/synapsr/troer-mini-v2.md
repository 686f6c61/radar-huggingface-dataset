# Synapsr/troer-mini-v2

## Resumen

Troer Mini v2 es un modelo de traducción automática neuronal especializado en bretón (en sus variedades peurunvan, oral KLT y vannetais o gwenedeg) y galó, en ambas direcciones con el francés. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas celtas, y se publica bajo licencia MIT. El modelo parte de `lgrobol/m2m100_418M_br_fr` (a su vez derivado de `facebook/m2m100_418M`) y se afina en parámetros completos para cubrir un hueco que los traductores comerciales no atienden: el galó no está soportado por Google Translate, DeepL ni NLLB-200.

Arquitectónicamente es un encoder-decoder M2M-100 de 483.906.560 parámetros (aproximadamente 484M), con formato de pesos safetensors y compatible con `M2M100ForConditionalGeneration` de Transformers. Su propuesta diferencial es el control explícito de variedad dialectal mediante etiquetas en la cadena de entrada (`[BR]`, `[BR-ORAL]`, `[BR-GWEN]`, `[GALO]`, `[FR]`) y la condicionalidad mediante glosario en línea.

Es relevante ahora porque demuestra que un modelo de menos de 500M de parámetros puede superar a sistemas comerciales y a modelos abiertos mucho mayores en una tarea de nicho, con un coste de inferencia de 0,04 s por frase en GPU y ejecución en tiempo real en CPU. El autor declara un salto de +18,0 chrF++ y triple BLEU respecto a la versión v1 del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | M2M-100 encoder-decoder (transformer seq2seq) |
| Parametros totales | 483.906.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bretón (peurunvan, oral KLT, vannetais/gwenedeg) y galó, bidireccional con francés |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers seq2seq) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder transformer de tipo M2M-100, la arquitectura multilingüe de Facebook AI presentada en 2020. Se parte del checkpoint `lgrobol/m2m100_418M_br_fr`, que ya incorporaba un ajuste fino bretón-francés, y se aplica un entrenamiento de parámetros completos en precisión BF16. El tamaño del paquete publicado es de 974,8 MB, coherente con los 484M de parámetros en BF16.

El autor describe un entrenamiento en tres etapas: primero un ajuste supervisado sobre un mega-corpus v4 de 428.000 pares; después un pulido con datos humanos de referencia (gold polish); y finalmente una fase de optimización de preferencias contrastiva (CPO). La model card menciona condicionalidad mediante glosario en línea y etiquetas de control dialectal insertadas en la entrada, lo que permite dirigir la salida hacia una variedad concreta sin cambiar de checkpoint. No se detalla la composición exacta del corpus ni el número total de tokens de entrenamiento.

## Capacidades

- Traducción bidireccional bretón-francés y galó-francés.
- Control explícito de variedad dialectal mediante etiquetas: `[BR]` (peurunvan estándar), `[BR-ORAL]` (KLT oral/radio), `[BR-GWEN]` (vannetais), `[GALO]` y `[FR]`.
- Condicionalidad por glosario en línea para forzar terminología o topónimos concretos.
- Generación seq2seq estándar compatible con el pipeline `translation` de Transformers.
- Ejecución en CPU y en dispositivos de borde (edge), declarada como tiempo real.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio: es un modelo puramente de traducción.

## Casos de uso

- Traducción de documentación administrativa y pública en Bretaña: el modelo cubre bretón estándar y galó, dos lenguas que los traductores comerciales no atienden, con la ventaja de la licencia MIT para su integración en portales institucionales.
- Subtitulado y transcripción de radio en bretón oral: la etiqueta `[BR-ORAL]` está pensada para registro oral KLT, y el autor declara 52,0 chrF++ en la pista de radio oral frente a 45,2 del portal OPAB.
- Localización de señalética y toponimia: la condicionalidad por glosario permite fijar topónimos y terminología oficial (TermOfis) sin reentrenar.
- Traducción en dispositivos de borde o sin conectividad: con 484M de parámetros y ejecución en CPU en tiempo real, cabe en entornos con recursos limitados donde no se puede llamar a una API en la nube.
- Preservación y digitalización de patrimonio lingüístico: traducción de corpus históricos en vannetais o galó para proyectos de archivo y estudio académico.
- Integración en editores y correctores: al ser un `M2M100ForConditionalGeneration` estándar, se puede insertar en pipelines de Transformers existentes sin adaptadores adicionales.
- Evaluación comparativa de MT para lenguas de bajos recursos: sirve como línea base reproducible con licencia permisiva para investigación en lenguas celtas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 ítems, 6 pistas, sin fuga de datos). La columna de verificación figura como no verificada en el model-index.

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 items) | 48,44 |
| BLEU global (48 items) | 30,28 |
| Fidelidad gramatical simbolica | 95,95 |
| chrF++ solo breton (40 items) | 52,46 |
| chrF++ peurunvan (estandar) | 66,07 |
| chrF++ mutaciones y sintaxis | 47,95 |
| chrF++ radio oral / KLT | 51,99 |
| chrF++ vannetais (gwenedeg) | 33,04 |
| chrF++ terminologia y toponimos | 58,24 |
| chrF++ galo (Haute-Bretagne) | 26,52 |

Comparativa aportada por el autor en la misma suite:

| Solucion | Global 48 (chrF++) | Breton 40 | BR → FR | FR → BR | Galo |
|---|---:|---:|---:|---:|---:|
| Synapsr Troer Max v3 (Peak) | 61,91 | 65,68 | 71,4 | 63,2 | 41,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | 54,8 | 65,4 | no soportado |
| Google Translate | 50,09 | 57,30 | 45,7 | 62,4 | no soportado |
| Troer Mini v2 (484M) | 48,44 | 52,46 | 67,4 | 45,7 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | 69,6 | no soportado | no soportado |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 32,6 | 29,3 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | 29,7 | 25,2 | no soportado |
| Apertium (basado en reglas) | 12,63 | 14,71 | 39,6 | no soportado | no soportado |
| DeepL / Meta NLLB-200 | no soportado | no soportado | — | — | no soportado |

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en BF16 para los pesos (974,8 MB de paquete); en FP32 serían aproximadamente 2 GB.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090) y en iGPU con memoria compartida suficiente.
- Ejecución en CPU declarada en tiempo real por el autor.
- Despliegue: pipeline `translation` de Transformers, `M2M100ForConditionalGeneration`; admite vLLM, TGI y llama.cpp según el soporte general de la arquitectura M2M-100, aunque el autor no detalla configuraciones específicas.
- Latencia declarada: 0,04 s por frase en GPU. Throughput no disponible.
- No se han publicado requisitos de cuantización (GGUF, AWQ, GPTQ) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ global (BrezhBench v1) | Licencia | Cobertura galó |
|---|---|---|---|---|---|
| Troer Mini v2 | 484M | no disponible | 48,44 | MIT | sí |
| lgrobol/m2m100_418M_br_fr | 418M | no disponible | 30,08 | no disponible en la informacion | no |
| Google MADLAD-400 3B | 3B | no disponible | 26,73 | no disponible en la informacion | no |
| TranslateGemma-12B (base) | 12B | no disponible | 30,02 | no disponible en la informacion | parcial (28,4) |

Frente a Google Translate (50,09 global) y al portal OPAB (54,29), Troer Mini v2 queda por debajo en la media global, pero supera a ambos en la dirección bretón→francés (67,4 frente a 54,8 y 45,7) y en radio oral (51,99 frente a 45,2). Es el único de la comparativa, junto con Troer Max v3, que ofrece cobertura de galó.

## Limitaciones y advertencias

- El galó obtiene chrF++ de 26,52, notablemente inferior al bretón estándar (66,07); la calidad en esta variedad es limitada.
- El vannetais (gwenedeg) rinde a 33,04 chrF++, muy por debajo del peurunvan, lo que refleja menor disponibilidad de datos para esa variedad.
- La dirección francés→bretón (45,7) es claramente más débil que bretón→francés (67,4).
- Los resultados de benchmarks están declarados por el autor y figuran como no verificados en el model-index; proceden de una suite propia de 48 ítems, de tamaño reducido.
- No se detalla la composición del corpus de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinación y de deriva terminológica en textos largos o dominios muy especializados; la condicionalidad por glosario mitiga parcialmente este punto pero requiere configuración manual.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo hereda posibles sesgos de los datos de `facebook/m2m100_418M` y de los corpus utilizados en el ajuste.
- No hay información sobre longitud máxima de contexto ni sobre cuantizaciones publicadas, lo que limita la planificación de despliegues en entornos con memoria muy restringida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-mini-v2
- Repositorio del autor: https://huggingface.co/Synapsr
- Modelo base intermedio: https://huggingface.co/lgrobol/m2m100_418M_br_fr
- Modelo base original: https://huggingface.co/facebook/m2m100_418M
- Portal Numérico OPAB (referencia comparativa): https://niverel.brezhoneg.bzh
- Resultados de benchmarks del autor: `eval/benchmark_competitors_48.json` en el repositorio del modelo
