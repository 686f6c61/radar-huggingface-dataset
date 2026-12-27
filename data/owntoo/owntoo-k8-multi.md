# owntoo/owntoo-k8-multi

## Resumen

`owntoo-k8-multi` es un modelo de traducción automática de código abierto desarrollado por owntoo, diseñado para cubrir las seis direcciones de traducción entre inglés, alemán y neerlandés (EN ↔ DE, EN ↔ NL y DE ↔ NL). Se presenta como una extensión modular de `owntoo-k8-228m` (que cubría únicamente EN ↔ DE) mediante la adición de un módulo de neerlandés, sin reentrenar los datos existentes de EN ↔ DE.

El modelo destaca por su eficiencia: con 363,3 millones de parámetros totales y 693 MiB en BF16, es capaz de ejecutarse íntegramente en CPU (2 núcleos) con un consumo de RAM de aproximadamente 1,39 GiB para las seis direcciones simultáneamente. Su expansión modular añade solo 257 MiB y 0,28 GiB de RAM operativa, manteniendo los resultados de EN ↔ DE bit a bit idénticos a los del modelo base.

La relevancia de esta versión radica en que consigue traducir DE ↔ NL automáticamente mediante un paso intermedio interno en inglés, sin disponer de ningún par de entrenamiento directo DE ↔ NL, y en que supera estadísticamente a modelos mucho mayores como NLLB-200-1.3B en todas las direcciones evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de traducción modular; detalles de la arquitectura no especificados) |
| Parametros totales | 363,3M |
| Parametros activos | 228,5M (EN ↔ DE) · 235,9M (EN ↔ NL) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (693 MiB), FP32 (1,99 GiB de RAM operativa) |
| Idiomas soportados | inglés (en), alemán (de), neerlandés (nl) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no están disponibles para descarga en este momento) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura modular en la que un módulo base (`owntoo-k8-228m`) cubre EN ↔ DE y se le añade un módulo de neerlandés de 257 MiB en BF16 para habilitar EN ↔ NL. La dirección DE ↔ NL se resuelve automáticamente en una sola llamada mediante un paso intermedio interno en inglés, sin ningún par de entrenamiento directo. No se han detallado en la información disponible los detalles internos de la arquitectura (tipo de transformer, mecanismos de atención, etc.).

El entrenamiento utilizó aproximadamente 13,45 millones de pares EN ↔ DE y 10,57 millones de pares EN ↔ NL, con cero pares DE ↔ NL. La preparación de datos, la evaluación y la expansión de idioma se realizaron localmente en una única GPU. Según el autor, la expansión modular no provoca pérdida de calidad en los idiomas existentes: EN ↔ DE permanece bit a bit idéntico al modelo base sin reentrenar sobre datos EN ↔ DE.

## Capacidades

- Traducción automática en seis direcciones: EN → DE, DE → EN, EN → NL, NL → EN, DE → NL y NL → DE.
- Traducción automática DE ↔ NL sin datos de entrenamiento directos, mediante paso intermedio en inglés.
- Ejecución íntegra en CPU sin GPU, con las seis direcciones cargadas simultáneamente en RAM.
- Expansión modular que preserva sin cambios los resultados de los idiomas existentes.
- Soporte multilingüe limitado a los tres idiomas indicados (EN, DE, NL).
- Modos de velocidad y calidad (fast vs. quality mode) según la evaluación del autor.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción de documentación técnica EN ↔ DE ↔ NL en entornos sin GPU: el modelo puede ejecutarse en CPU con 2 núcleos y ~1,39 GiB de RAM, lo que lo hace adecuado para servidores modestos o dispositivos embebidos.
- Localización de sitios web multilingües entre inglés, alemán y neerlandés: permite generar versiones en los tres idiomas manteniendo las seis direcciones activas en memoria con un consumo inferior a 1,5 GiB.
- Traducción de correspondencia comercial EN ↔ DE / DE ↔ NL: la velocidad de 0,54–0,94 s por frase en BF16 sobre 2 núcleos resulta viable para volúmenes moderados de correo o documentos.
- Atención al cliente en regiones con comunidades lingüísticas alemana y neerlandesa: el modelo puede integrarse como servicio de traducción en tiempo real para chats o tickets sin depender de infraestructura GPU.
- Procesamiento por lotes de contenido editorial en EN, DE y NL: la disponibilidad de las seis direcciones en memoria permite clasificar y traducir lotes heterogéneos sin recargar modelos.
- Traducción offline en entornos de privacidad estricta (sanidad, administración pública): al ser ejecutable en CPU y no depender de servicios en la nube, puede desplegarse en infraestructura aislada.
- Evaluación y comparación de sistemas de traducción en investigación: el modelo sirve como baseline ligero para experimentos de MT en tres idiomas europeos con recursos limitados.

## Benchmarks y rendimiento

Resultados agregados en las seis direcciones (EN ↔ DE, EN ↔ NL, DE ↔ NL):

| Benchmark | Modelo (tamaño) | < 0,50 | COMET | MetricX-24 | chrF++ | BLEU |
|---|---|---:|---:|---:|---:|---:|
| NTREX-128 (11.982 líneas) | MADLAD-400-3B (2,94B) | 20 | 0,8710 | 1,915 | 59,72 | 34,58 |
| NTREX-128 (11.982 líneas) | owntoo-k8-multi (363M / 693 MiB) | 25 | 0,8663 | 2,072 | 59,22 | 34,02 |
| NTREX-128 (11.982 líneas) | NLLB-200-1.3B (1,37B) | 34 | 0,8626 | 2,151 | 58,57 | 33,65 |
| FLORES-200 devtest (6.072 líneas) | MADLAD-400-3B (2,94B) | 1 | 0,8806 | 1,404 | 59,07 | 33,16 |
| FLORES-200 devtest (6.072 líneas) | owntoo-k8-multi (363M / 693 MiB) | 1 | 0,8750 | 1,591 | 58,24 | 32,00 |
| FLORES-200 devtest (6.072 líneas) | NLLB-200-1.3B (1,37B) | 6 | 0,8723 | 1,798 | 56,95 | 31,12 |

Resultados EN ↔ NL (NTREX-128, 3.994 líneas / FLORES-200, 2.024 líneas):

| Suite | Modelo | < 0,50 | COMET avg. | EN → NL | NL → EN | MetricX-24 | chrF++ | BLEU |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| NTREX-128 | MADLAD-400-3B | 8 | 0,8748 | 0,8677 | 0,8819 | 2,279 | 62,59 | 38,34 |
| NTREX-128 | owntoo-k8-multi | 8 | 0,8740 | 0,8683 | 0,8796 | 2,318 | 62,28 | 37,93 |
| NTREX-128 | NLLB-200-1.3B | 13 | 0,8716 | 0,8634 | 0,8797 | 2,360 | 62,22 | 38,38 |
| FLORES-200 | MADLAD-400-3B | 0 | 0,8785 | 0,8810 | 0,8760 | 1,775 | 57,62 | 30,85 |
| FLORES-200 | owntoo-k8-multi | 0 | 0,8752 | 0,8785 | 0,8719 | 1,907 | 56,83 | 29,65 |
| FLORES-200 | NLLB-200-1.3B | 1 | 0,8727 | 0,8731 | 0,8724 | 2,147 | 56,20 | 29,79 |

No se han publicado resultados detallados de DE ↔ NL en la información disponible (el texto de la model card se corta en esa sección).

## Requisitos de hardware

- VRAM: no requiere GPU; ejecutable en CPU con 2 núcleos.
- RAM operativa (seis direcciones simultáneas): ~1,39 GiB en BF16 (~1,51 GiB pico); ~1,99 GiB en FP32 (~2,29 GiB pico).
- Tamaño en disco de pesos: 693 MiB en BF16 (436 MiB base + 257 MiB módulo NL).
- GPU recomendadas: no aplica; el modelo está optimizado para CPU.
- Cabe en GPU de consumo: no aplica (diseño CPU-first).
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama o TGI no aparecen en la información); el autor menciona ejecución aislada en procesos y una demo en Hugging Face Spaces.
- Latencia y rendimiento medidos (2 núcleos físicos, AMD Ryzen 7 9800X3D, frases típicas de 15–20 palabras):
  - Directo (EN ↔ DE, EN ↔ NL): ~0,54–0,94 s por frase en BF16 (28–48 tok/s).
  - DE ↔ NL: ~1,06–1,93 s por frase (16–28 tok/s).
  - Los vCPU compartidos en la nube pueden ser ligeramente más lentos según la CPU anfitriona.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | COMET (NTREX-128) | MetricX-24 (NTREX-128) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| owntoo-k8-multi | 363,3M (activos 228,5M / 235,9M) | EN, DE, NL | 0,8663 | 2,072 | no disponible | Demo online; pesos no descargables |
| NLLB-200-1.3B | 1,37B | 200 idiomas | 0,8626 | 2,151 | no disponible en la información | Modelo ampliamente disponible |
| MADLAD-400-3B | 2,94B | 400 idiomas | 0,8710 | 1,915 | no disponible | Modelo ampliamente disponible |

`owntoo-k8-multi` supera a NLLB-200-1.3B en las seis direcciones en NTREX-128 y FLORES-200, y empata estadísticamente con MADLAD-400-3B en EN ↔ NL (NTREX-128), pese a ser hasta 8 veces más pequeño que este último.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- Los pesos no están disponibles para descarga en este momento; solo existe una demo en Hugging Face Spaces.
- Cobertura lingüística limitada a EN, DE y NL; no apto para otros idiomas.
- La dirección DE ↔ NL emplea un paso intermedio en inglés, lo que puede introducir errores de cascada y duplica la latencia (1,06–1,93 s/frase frente a 0,54–0,94 s en direcciones directas).
- Riesgo de alucinación en frases muy largas o dominios muy especializados no evaluados en los benchmarks.
- Sesgos no evaluados en la información disponible.
- Las mediciones de velocidad se realizaron en hardware concreto (Ryzen 7 9800X3D, 2 núcleos); en vCPU compartidas el rendimiento puede degradarse.
- No se proporcionan resultados detallados de DE ↔ NL en los benchmarks publicados en la model card (el texto disponible se interrumpe).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owntoo/owntoo-k8-multi
- Modelo base: https://huggingface.co/owntoo/owntoo-k8-228m
- Demo en vivo: https://huggingface.co/spaces/devo111/owntoo-translator
- README en alemán: README_DE.md (referenciado en la model card, sin URL directa disponible)
