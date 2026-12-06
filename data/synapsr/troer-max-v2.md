# Synapsr/troer-max-v2

## Resumen

Troer Max v2 es un adaptador LoRA de traducción automática para bretón y galó, desarrollado por Synapsr dentro de su familia de modelos de traducción Troer (que significa "traductor" en bretón). El modelo se construye sobre el adaptador QLoRA sobre la versión cuantizada a 4 bits en MLX del modelo TranslateGemma-12B-IT de Google, un modelo de traducción basado en la arquitectura Gemma 3. Resuelve el problema de la traducción de alta calidad entre francés y las variedades del bretón (peurunvan, vannetés/gwenedeg y radio oral/KLT) y el galó, lenguas celtas y romances de Bretaña con escasa representación en los sistemas de traducción generalistas.

La relevancia del modelo radica en su enfoque especializado: un adaptador compacto de 65,5 MB que se aplica sobre un modelo base de 12B cuantizado, con un entrenamiento de 750 pasos sobre un corpus verificado de casi 25 000 pares multidiálecto. Según los datos declarados por el autor, supera ampliamente al modelo base sin ajustar (30,02 chrF++ / 6,33 BLEU en modo zero-shot) y reduce a cero los errores gramaticales típicos del bretón, como las mutaciones iniciales o la alomorfia del artículo.

El modelo está pensado para despliegue en Apple Silicon mediante MLX y la librería mlx-lm, con un modo rápido de inferencia que promedia 4,48 s por frase en un chip M2. Su licencia es la de Gemma (Gemma Terms of Use), lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TranslateGemma-12B-IT (base Gemma 3) cuantizado a 4 bits en MLX + adaptador QLoRA (rank 16, 12 capas) |
| Parámetros totales | 12B (modelo base); adaptador LoRA de 65,49 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX) para el modelo base; el adaptador se distribuye en safetensors |
| Idiomas soportados | Bretón peurunvan (br), radio oral/KLT, vannetés (gwenedeg), galó (Haute-Bretagne) ↔ francés (fr) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | adapters.safetensors (adaptador LoRA para MLX); modelo base en formato MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 aplicado sobre 12 capas del modelo TranslateGemma-12B-IT cuantizado a 4 bits en MLX. El entrenamiento se realizó con MLX QLoRA durante 750 pasos, con un escalado de 2,0, acumulación de gradiente de 4, checkpointing de gradiente activado, decaimiento coseno con tasa de aprendizaje 4e-5 y pérdida enmascarada por prompt. La pérdida de validación con longitud fija de 64 quedó en 2,4426.

El corpus de entrenamiento es el denominado Super-Corpus v3, con 24 995 pares multidiálecto verificados y sin fugas (leak-free). Incluye bretón peurunvan, radio oral/KLT, vannetés moderno con retrotraducciones de Radio Breizh, terminología y topónimos procedentes de TermOfis y KerOfis, y galó. La innovación principal es el enrutamiento híbrido de doble motor (Smart Dual-Engine), que en el modo rápido deriva la dirección bretón→francés al modelo lgrobol/m2m100_418M_br_fr, alcanzando 0,59 s por frase con 71,40 chrF++ en esa dirección. El adaptador admite conmutación instantánea sin recarga (AdapterToggle) para alternar entre las rutas galó→francés y francés→bretón.

## Capacidades

- Traducción bidireccional entre francés y bretón en sus variedades peurunvan, radio oral/KLT y vannetés (gwenedeg).
- Traducción bidireccional entre francés y galó (Haute-Bretagne).
- Cumplimiento estricto de la gramática del bretón: mutaciones iniciales, alomorfia del artículo (ar/an/al, ur/un/ul, er/en/el en vannetés) y preposiciones.
- Precisión terminológica y de topónimos del 95,8 % según los datos del autor.
- Modo rápido de producción con enrutamiento híbrido de doble motor para reducir latencia.
- Conmutación de adaptador sin recarga para alternar rutas de traducción.
- Soporte de inferencia en Apple Silicon mediante MLX y mlx-lm.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de prensa y medios locales: el modelo traduce artículos periodísticos en bretón peurunvan con estricto respeto a las mutaciones y al artículo, adecuado para digitalizar y difundir contenido de medios bretones.
- Localización de documentación institucional: traducción de textos administrativos y culturales entre francés y bretón para organismos públicos y asociaciones, aprovechando la alta fidelidad terminológica basada en TermOfis y KerOfis.
- Subtitulado y transcripción de radio: el soporte de radio oral/KLT permite traducir fragmentos de emisiones y boletines informativos de Radio Breizh al francés.
- Preservación del galó: traducción de textos en galó de Haute-Bretagne al francés y viceversa, una variedad con muy pocos recursos y escasa cobertura en sistemas generalistas.
- Atención al ciudadano bilingüe: integración en servicios de atención que reciban consultas en bretón o galó y necesiten responder en francés, con el modo rápido para baja latencia (0,59 s por frase en bretón→francés).
- Investigación lingüística y dialectología: generación de traducciones de referencia para comparar variedades (peurunvan frente a gwenedeg) y estudiar fenómenos morfológicos como la alomorfia del artículo.
- Enseñanza de lenguas celtas: herramienta de apoyo para estudiantes de bretón y galó que necesiten traducciones con corrección gramatical verificada.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre BrezhBench v1 Audited Multi-Dialect Suite (48 ítems, 6 pistas, sin fugas):

| Métrica | Valor |
|---|---|
| chrF++ (global, 6 pistas) | 54,96 |
| BLEU (global, 6 pistas) | 31,98 |
| Fidelidad gramatical simbólica | 98,48 % |
| Precisión de terminología y topónimos | 95,8 % |
| chrF++ (Peurunvan, estándar) | 66,95 |
| chrF++ (mutaciones y sintaxis) | 63,11 |
| chrF++ (radio oral / KLT) | 52,50 |
| chrF++ (vannetés, gwenedeg) | 38,56 |
| chrF++ (terminología y topónimos) | 64,71 |
| chrF++ (galó, Haute-Bretagne) | 42,61 |

Modo rápido (Fast Mode, 4,48 s por frase de media en M2):

| Métrica | Valor |
|---|---|
| chrF++ (modo rápido) | 53,64 |
| BLEU (modo rápido) | 30,60 |
| Fidelidad gramatical simbólica (modo rápido) | 98,07 % |

Comparación con el modelo base sin ajustar declarada por el autor: TranslateGemma-12B en zero-shot obtiene 30,02 chrF++ y 6,33 BLEU, frente a los 54,96 chrF++ y 31,98 BLEU de Troer Max v2 (una mejora de +24,94 chrF++ y 5,05× en BLEU). En la dirección bretón→francés con enrutamiento híbrido se alcanzan 71,40 chrF++ a 0,59 s por frase.

## Requisitos de hardware

- VRAM estimada: el modelo base de 12B en 4 bits requiere aproximadamente 7-8 GB de memoria unificada o VRAM; el adaptador añade solo 65,5 MB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el soporte nativo de MLX; en el autor se reportan 4,48 s por frase en un M2.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada; en GPU NVIDIA se requeriría conversión del formato MLX.
- Opciones de despliegue: MLX y mlx-lm (soporte nativo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: 4,48 s por frase de media en modo normal y 0,59 s por frase en bretón→francés con el modo rápido de doble motor, según datos del autor en M2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (chrF++ global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Max v2 | 12B (base) + LoRA 65,5 MB | no disponible | 54,96 | gemma | Hugging Face (MLX) |
| TranslateGemma-12B-IT (zero-shot) | 12B | no disponible | 30,02 | gemma | Hugging Face |
| lgrobol/m2m100_418M_br_fr | 418M | no disponible | 71,40 (solo br→fr) | no disponible | Hugging Face |

El modelo base sin ajustar sirve como referencia directa de la mejora obtenida con el adaptador. El modelo m2m100_418M_br_fr se usa como motor especializado en la ruta bretón→francés del modo rápido y obtiene mejor chrF++ en esa dirección concreta, aunque con menor cobertura de variedades y dialectos. No se dispone de datos de otros modelos comparables de traducción bretón-francés en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El rendimiento en vannetés (gwenedeg) es notablemente inferior (38,56 chrF++) que en peurunvan (66,95), lo que refleja la menor disponibilidad de datos de esa variedad.
- El galó obtiene 42,61 chrF++, por debajo de las variedades bretonas, lo que limita su uso en producción para esa lengua.
- El modelo está especializado exclusivamente en bretón, galó y francés; no cubre otras lenguas.
- La licencia Gemma (Gemma Terms of Use) impone restricciones al uso comercial que deben revisarse antes de desplegar en producción.
- El despliegue está orientado a MLX y Apple Silicon; no se documentan rutas de despliegue para GPU NVIDIA u otros entornos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto máxima.
- El corpus de evaluación es reducido (48 ítems), lo que limita la robustez estadística de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v2
- Modelo base MLX: https://huggingface.co/mlx-community/translategemma-12b-it-4bit
- Modelo base original: https://huggingface.co/google/translategemma-12b-it
- Perfil del autor: https://huggingface.co/Synapsr
- Motor del modo rápido bretón→francés: https://huggingface.co/lgrobol/m2m100_418M_br_fr
- Release v2.0.0: https://huggingface.co/Synapsr/troer-max-v2/tree/v2.0.0
