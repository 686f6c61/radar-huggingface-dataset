# paleblue-2032/mio-zenz-v1

## Resumen

mio-zenz-v1 es un modelo neuronal de conversión de kana a kanji (かな漢字変換) diseñado específicamente para Mio, un sistema de entrada de texto (IME) japonés de ejecución local desarrollado por paleblue-2032. El modelo resuelve el problema clásico de la desambiguación de homófonos en japonés: dado un texto en kana, selecciona los kanji correctos según el contexto. Se distribuye en formato GGUF cuantizado, lo que permite ejecutarlo íntegramente en local sin dependencias de servicios en la nube.

Técnicamente deriva de dos modelos de la familia zenz de Miwa-Keita: `zenz-v2.5-medium` (310M parámetros) y `zenz-v3.1-small` (90M parámetros), ambos bajo licencia CC-BY-SA-4.0. Sobre esa base se aplicó un ajuste fino con LoRA y DPOP (DPO-Positive) orientado a mejorar la discriminación de homófonos y equilibrar el registro entre lenguaje técnico-científico y expresiones cotidianas.

La relevancia actual radica en que ofrece conversión kana-kanji de calidad superior a sus modelos base con un coste de recursos mínimo: la variante de 310M en Q4_K_M ocupa unos 194 MB y la de 90M en Q5_K_M unos 67 MB. Está pensado para integrarse como componente de un IME de escritorio, no como modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia zenz; detalles internos no disponibles) |
| Parametros totales | 309.504.000 (variante medium); 90M (variante small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (medium), Q5_K_M (small) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos de `zenz-v2.5-medium` y `zenz-v3.1-small`, modelos de la familia zenz especializados en conversión kana-kanji. Sobre ellos se aplicó un ajuste con LoRA combinado con DPOP (DPO-Positive), una variante de optimización por preferencias orientada a contrastar pares de conversiones correctas e incorrectas para mejorar la discriminación contextual de homófonos.

El conjunto de datos de ajuste consistió en 9.738 pares construidos de forma completamente simétrica 1:1 y sin filtración (leakage) con el conjunto de evaluación `heldout`. El entrenamiento buscó equilibrar el rendimiento entre expresiones de registro técnico-científico y lenguaje cotidiano. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del corpus ni innovaciones arquitectónicas adicionales más allá del ajuste por preferencias.

## Capacidades

- Conversión de kana a kanji (かな漢字変換) con desambiguación de homófonos dependiente del contexto.
- Selección del kanji correcto entre candidatos homófonos según la frase circundante (por ejemplo, distinguir lecturas idénticas con significados distintos).
- Manejo de vocabulario de registro técnico-científico y de expresiones cotidianas gracias al ajuste equilibrado.
- Ejecución completamente local en formato GGUF, apta para CPU sin GPU dedicada.
- Integración nativa con el IME Mio mediante su aplicación de configuración (`mio-settings`).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; su alcance es la conversión de entrada de texto.

## Casos de uso

- IME de escritorio en japonés: el modelo se carga como motor de conversión kana-kanji y transforma la entrada del usuario en tiempo real, aprovechando su reducido tamaño para mantener latencia baja en escritura interactiva.
- Escritura técnica y científica en japonés: la variante medium, con 56/56 en la prueba de homófonos, es adecuada para redactar documentación donde términos homófonos deben resolverse con precisión.
- Equipos con recursos limitados: la variante small (90M, Q5_K_M, ~67 MB) permite conversión de calidad cercana a la medium en portátiles modestos o entornos sin GPU, con una velocidad de inferencia aproximadamente 1,6 veces superior.
- Entornos sin conexión o con requisitos de privacidad: al ejecutarse íntegramente en local, el texto del usuario no sale del dispositivo, lo que resulta idóneo para entornos corporativos o de investigación con datos sensibles.
- Integración en distribuciones de escritorio Linux: el modelo se coloca en `~/.local/share/mio/models/` y se gestiona desde la pestaña de diccionario/IA de `mio-settings`, lo que facilita su despliegue en estaciones de trabajo.
- Evaluación y desarrollo de IME neuronales: sirve como referencia reproducible para comparar estrategias de ajuste por preferencias (DPOP) en tareas de conversión de entrada, dado que publica resultados sobre un benchmark propio de 155 preguntas.

## Benchmarks y rendimiento

Resultados sobre el benchmark Mio de 155 preguntas (según la model card):

| Modelo | Conversión general (/32) | Homófonos (/56) | Contexto no visto (/67) | Total (/155) |
|---|---:|---:|---:|---:|
| zenz-v3.1-small (upstream 90M) | 29 | 47 | 54 | 130 |
| zenz-v2.5-medium (upstream 310M) | 31 | 51 | 56 | 138 |
| mio-zenz-v1-small (90M, Q5_K_M) | 30 | 52 | 61 | 143 |
| mio-zenz-v1-medium (310M, Q4_K_M) | 31 | 56 | 58 | 145 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el benchmark Mio es específico de la tarea de conversión kana-kanji.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la variante medium en Q4_K_M ocupa ~194 MB y la small en Q5_K_M ~67 MB, por lo que cabe holgadamente en memoria RAM de cualquier equipo.
- GPU recomendadas: no necesarias; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, pero no es un requisito.
- Cabe en cualquier GPU consumer e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF; integración nativa con el IME Mio. No se documentan despliegues con vLLM o TGI.
- Latencia y throughput: la model card indica que la variante small es aproximadamente 1,6 veces más rápida que la medium; no se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark Mio (/155) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mio-zenz-v1-medium | 310M | no disponible | 145 | CC-BY-SA-4.0 | GGUF en HF |
| mio-zenz-v1-small | 90M | no disponible | 143 | CC-BY-SA-4.0 | GGUF en HF |
| zenz-v2.5-medium (upstream) | 310M | no disponible | 138 | CC-BY-SA-4.0 | HF |
| zenz-v3.1-small (upstream) | 90M | no disponible | 130 | CC-BY-SA-4.0 | HF |

Las dos variantes de mio-zenz-v1 superan a sus respectivos modelos base en el benchmark Mio, con especial mejora en la prueba de homófonos y en contexto no visto para la variante small.

## Limitaciones y advertencias

- Ámbito restringido: el modelo está especializado exclusivamente en conversión kana-kanji; no es un modelo de propósito general y no debe emplearse para generación libre de texto, código o razonamiento.
- Idioma único: solo soporta japonés; no hay capacidades multilingües documentadas.
- Sesgos: no se documentan análisis de sesgos; al derivar de corpus japoneses, puede reflejar sesgos presentes en los datos de origen.
- Alucinación: en tareas de conversión puede producir kanji contextualmente plausibles pero incorrectos; conviene validar en dominios muy especializados.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Contexto: no se especifica la longitud máxima de contexto, por lo que no se garantiza el comportamiento en entradas muy largas.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo reciente con escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/paleblue-2032/mio-zenz-v1
- Repositorio del IME Mio: https://github.com/paleblue-2032/mio
- Modelo base zenz-v2.5-medium: https://huggingface.co/Miwa-Keita/zenz-v2.5-medium
- Modelo base zenz-v3.1-small: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
