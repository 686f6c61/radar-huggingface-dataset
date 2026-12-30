# owntoo/owntoo-k8-multi

## Resumen

`owntoo-k8-multi` es un modelo modular de traducción automática desarrollado por el usuario `owntoo`, que cubre las 12 direcciones de traducción entre inglés, alemán, neerlandés y francés (EN, DE, NL y FR). Se construye sobre el núcleo `owntoo-k8-228m` (EN ↔ DE) y añade módulos independientes para neerlandés y francés, cada uno de los cuales aporta 257 MiB en BF16 y unos 0,13–0,28 GiB de RAM operativa sobre el núcleo compartido.

El modelo destaca por su enfoque modular: al añadir el módulo de francés, las direcciones EN ↔ DE y EN ↔ NL permanecen bit a bit idénticas sin reentrenar sobre datos existentes, lo que elimina la pérdida de calidad en idiomas ya soportados. Las direcciones no inglesas (DE ↔ NL, DE ↔ FR, NL ↔ FR) se resuelven internamente mediante un paso intermedio por inglés, sin pares de entrenamiento directos entre esos idiomas.

Con 498,1M de parámetros totales (228,5M activos para EN ↔ DE y 235,9M para EN ↔ NL / EN ↔ FR) y 950 MiB en BF16, está diseñado para ejecutarse íntegramente en CPU sin GPU, con un consumo de RAM operativa de ~1,52 GiB (BF16) para las 12 direcciones simultáneamente. Según los datos de la model card, supera estadísticamente a NLLB-200-1.3B en las 12 direcciones evaluadas en NTREX-128 y FLORES-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modular (núcleo compartido + módulos de idioma); arquitectura base no detallada |
| Parametros totales | 498,1M |
| Parametros activos | 228,5M (EN ↔ DE); 235,9M (EN ↔ NL / EN ↔ FR) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (mencionados en la model card); no se detallan otras cuantizaciones |
| Idiomas soportados | Inglés, alemán, neerlandés, francés (12 direcciones) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no están disponibles para descarga en este momento) |

## Arquitectura y entrenamiento

El modelo sigue un diseño modular en el que un núcleo compartido sirve a EN ↔ DE y EN ↔ NL, y cada idioma adicional se incorpora como un módulo separable de 257 MiB en BF16. Esta separación permite que las direcciones ya existentes permanezcan bit a bit idénticas al añadir nuevos idiomas, sin reentrenamiento sobre los datos previos. Las direcciones entre idiomas no ingleses (DE ↔ NL, DE ↔ FR, NL ↔ FR) se ejecutan en dos pasos a través del inglés como pivote, sin pares directos de entrenamiento entre esos idiomas.

Los datos de entrenamiento comprenden aproximadamente 13,45M de pares EN ↔ DE, 10,57M de pares EN ↔ NL y 11,40M de pares EN ↔ FR, con 0 pares directos para DE ↔ NL, DE ↔ FR y NL ↔ FR. La preparación de datos, la evaluación y la expansión modular se realizaron localmente en una sola GPU. No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Traducción automática en 12 direcciones entre inglés, alemán, neerlandés y francés.
- Traducción directa en un solo paso para EN ↔ DE, EN ↔ NL y EN ↔ FR.
- Traducción en dos pasos (vía inglés) para DE ↔ NL, DE ↔ FR y NL ↔ FR, de forma automática en una sola llamada.
- Ejecución íntegra en CPU sin GPU, con las 12 direcciones cargadas simultáneamente en RAM.
- Expansión modular de idiomas sin pérdida de calidad en los idiomas existentes.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción documental multilingüe en servidores sin GPU: el modelo mantiene las 12 direcciones cargadas en ~1,52 GiB de RAM en CPU, lo que permite traducir documentación técnica entre EN, DE, NL y FR en entornos sin acelerador gráfico.
- Localización de productos para mercados europeos: cubre las combinaciones entre los cuatro idiomas europeos más habituales en comercio electrónico, con módulos independientes que permiten añadir o retirar idiomas según el mercado.
- Atención al cliente multilingüe en tiempo real: con ~0,67–1,14 s por frase en 2 núcleos de CPU para direcciones directas, es viable traducir mensajes de soporte en un servicio de chat sin infraestructura GPU.
- Traducción de contenido editorial EN ↔ FR: el módulo de francés obtiene 42,73 de BLEU en WMT14 EN → FR, por delante de NLLB-200-1.3B (42,24) y MADLAD-400-3B (42,54), lo que lo hace adecuado para textos de calidad media-alta.
- Procesamiento de datos multilingües en pipelines de NLP: como traductor intermedio para normalizar corpus en DE, NL y FR hacia inglés antes de alimentar otros modelos de análisis.
- Despliegue en dispositivos con recursos limitados: el modelo funciona con 2 núcleos de CPU y ~1,77 GiB de pico en BF16, adecuado para entornos embebidos o contenedores con poca memoria.
- Traducción interna de comunicaciones corporativas entre oficinas europeas: cubre las combinaciones DE ↔ NL, DE ↔ FR y NL ↔ FR mediante el pivote inglés sin necesidad de modelos específicos por par.

## Benchmarks y rendimiento

Resultados globales en las 12 direcciones (EN ↔ DE, EN ↔ NL, EN ↔ FR, DE ↔ NL, DE ↔ FR, NL ↔ FR):

| Benchmark | Modelo (tamaño) | < 0.50 (↓) | COMET (↑) | MetricX-24 (↓) | chrF++ (↑) | BLEU (↑) |
|---|---|---:|---:|---:|---:|---:|
| NTREX-128 (23.964 líneas) | MADLAD-400-3B (2,94B) | 46 | 0,8599 | 2,135 | 58,14 | 33,10 |
| NTREX-128 (23.964 líneas) | owntoo-k8-multi (498M / 950 MiB) | 74 | 0,8522 | 2,369 | 57,20 | 31,96 |
| NTREX-128 (23.964 líneas) | NLLB-200-1.3B (1,37B) | 83 | 0,8493 | 2,419 | 56,65 | 31,61 |
| FLORES-200 devtest (12.144 líneas) | MADLAD-400-3B (2,94B) | 3 | 0,8756 | 1,538 | 60,30 | 35,40 |
| FLORES-200 devtest (12.144 líneas) | owntoo-k8-multi (498M / 950 MiB) | 6 | 0,8686 | 1,752 | 59,23 | 33,99 |
| FLORES-200 devtest (12.144 líneas) | NLLB-200-1.3B (1,37B) | 12 | 0,8667 | 1,924 | 58,12 | 33,34 |

Resultados específicos de EN ↔ FR:

| Suite | Modelo (tamaño) | < 0.50 (↓) | COMET avg. (↑) | EN → FR | FR → EN | MetricX-24 (↓) | chrF++ (↑) | BLEU (↑) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| NTREX-128 (3.994 líneas) | MADLAD-400-3B (2,94B) | 15 | 0,8609 | 0,8486 | 0,8733 | 2,702 | 60,81 | 37,25 |
| NTREX-128 (3.994 líneas) | owntoo-k8-multi (+257 MiB) | 12 | 0,8563 | 0,8442 | 0,8685 | 2,850 | 60,03 | 36,05 |
| NTREX-128 (3.994 líneas) | NLLB-200-1.3B (1,37B) | 11 | 0,8557 | 0,8442 | 0,8672 | 2,854 | 60,53 | 36,88 |
| FLORES-200 (2.024 líneas) | MADLAD-400-3B (2,94B) | 0 | 0,8894 | 0,8846 | 0,8941 | 1,818 | no disponible | no disponible |

Datos adicionales citados en la model card: el módulo de francés obtiene 0,8867 frente a 0,8845 de NLLB-200-1.3B en FLORES-200 (z = +2,55, 0 outliers < 0,50) y 42,73 de BLEU en WMT14 EN → FR, por delante de NLLB-200-1.3B (42,24) y MADLAD-400-3B (42,54).

## Requisitos de hardware

- RAM operativa para las 12 direcciones en CPU: ~1,52 GiB en BF16 (1,77 GiB de pico) y ~2,47 GiB en FP32 (2,78 GiB de pico).
- No requiere GPU; funciona íntegramente en CPU con 2 núcleos físicos.
- Velocidad en 2 núcleos de CPU (AMD Ryzen 7 9800X3D, frases típicas de 15–20 palabras):
  - Direcciones directas (EN ↔ DE/NL/FR): ~0,67–1,14 s por frase (23–40 tok/s) en BF16.
  - Direcciones en dos pasos (DE ↔ NL, DE ↔ FR, NL ↔ FR): ~1,29–2,06 s por frase (16–25 tok/s).
- Huella de pesos: 950 MiB en BF16 (436 MiB de núcleo base + 257 MiB de NL + 257 MiB de FR).
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible en la información proporcionada. La model card menciona una demo en vivo en Hugging Face Spaces.
- En vCPUs compartidas de nube el rendimiento puede ser ligeramente inferior según el host.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas (direcciones) | COMET NTREX-128 | COMET FLORES-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| owntoo-k8-multi | 498,1M totales (228,5–235,9M activos) | EN, DE, NL, FR (12 direcciones) | 0,8522 | 0,8686 | no disponible | Solo demo en vivo; pesos no descargables |
| NLLB-200-1.3B | 1,37B | Multilingüe (200 idiomas) | 0,8493 | 0,8667 | no disponible | Disponible en Hugging Face |
| MADLAD-400-3B | 2,94B | Multilingüe (400 idiomas) | 0,8599 | 0,8756 | no disponible | Disponible en Hugging Face |

Según la model card, `owntoo-k8-multi` supera estadísticamente a NLLB-200-1.3B en las 12 direcciones evaluadas (+0,0029 COMET en NTREX-128, z = +8,61; +0,0019 COMET en FLORES-200, z = +4,68) y gana en las 12 direcciones a NLLB-200-1.3B en MetricX-24, pese a tener menos de la mitad de parámetros. Frente a MADLAD-400-3B, que obtiene mejores métricas globales, el modelo de owntoo requiere aproximadamente una sexta parte de parámetros y funciona en CPU.

## Limitaciones y advertencias

- Los pesos no están disponibles para descarga en este momento; la única vía de acceso indicada es la demo en vivo en Hugging Face Spaces, lo que limita su uso en producción.
- No se especifica la licencia, por lo que no se puede confirmar si el uso comercial está permitido.
- Las direcciones DE ↔ NL, DE ↔ FR y NL ↔ FR no tienen pares de entrenamiento directos y dependen de una traducción en dos pasos vía inglés, con el consiguiente riesgo de propagación de errores y mayor latencia (~1,29–2,06 s por frase frente a ~0,67–1,14 s en direcciones directas).
- Solo cubre 4 idiomas (EN, DE, NL, FR); no hay soporte para otras lenguas.
- No se documenta la longitud máxima de contexto, lo que impide conocer los límites para documentos largos.
- Como en cualquier traductor neuronal, existe riesgo de alucinación, omisión o alteración de contenido en textos ambiguos o con terminología especializada.
- No se proporcionan datos sobre sesgos por dominio, género o variante dialectal.
- La evaluación se realizó en una CPU concreta (AMD Ryzen 7 9800X3D); en vCPUs de nube el rendimiento puede ser inferior.
- La ficha del modelo está mayoritariamente en inglés y no detalla el proceso de alineación ni la composición exacta de los corpus de entrenamiento más allá del número de pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owntoo/owntoo-k8-multi
- Núcleo base `owntoo-k8-228m`: https://huggingface.co/owntoo/owntoo-k8-228m
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/devo111/owntoo-translator
- README en alemán: README_DE.md (referenciado en la model card, sin URL directa disponible)
