# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX es una compilación podada y cuantizada en formato MLX de Mistral 5 Nano (NemoChonk-95B-A7B), un modelo de mezcla de expertos (MoE) de 95B parámetros totales y 7B activos desarrollado originalmente por Mistral AI. La versión publicada por el usuario sh0wie aplica REAP (Reap the Experts Accelerated Pruning) con asignación flexible de expertos por capa: reduce los expertos del tronco de 512 a un rango adaptativo de 288–496 (media de 384), dejando intacto el cabezal de borrador MTP con 512 expertos.

El resultado es un checkpoint de 37.8 GiB (40.6 GB de tamaño de repositorio) que conserva un 94.82% de acuerdo de tokens con el modelo original de 512 expertos, con KL de 0.0193 y 4/4 pruebas de código superadas. Frente al build Q4 MLX sin podar (49.0 GiB) ahorra 11.2 GiB, y frente al BF16 de referencia (59.8 GiB) elimina 22 GiB, lo que permite encajar el modelo en equipos Apple Silicon de 48 GB de memoria unificada.

Su relevancia reside en que demuestra que una poda no uniforme de expertos puede preservar la calidad de configuraciones más grandes con menos memoria, manteniendo los 10 expertos activos por token del modelo original y, por tanto, la misma velocidad de cómputo activo. Está diseñado específicamente para el runtime chonkmetal, que lee los recuentos de expertos por capa directamente de `config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con poda REAP flexible, 28 capas MoE de tronco y cabezal de borrador MTP (multi-token prediction) |
| Parametros totales | 95B (modelo base NemoChonk-Nano-95B-A7B; recuento no verificado en este build podado) |
| Parametros activos | 7B (10 expertos activos por token) |
| Longitud de contexto | Hasta 512K tokens verificados en pruebas multi-needle (12/12 recuperaciones exactas entre 64K y 512K) |
| Tipos de cuantizacion | 4 bits; expertos nativos en MXFP4 (4-bit, tensor sin tocar) y tronco en 4-bit afín (affine) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors (formato MLX), tamaño de descarga 37.8 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE de transformer con 28 capas MoE en el tronco, 512 expertos totales y 10 expertos activos por token. Este build REAP-384-Flex aplica una poda no uniforme: conserva hasta 496 de 512 expertos en las capas tempranas (las más sensibles) y pruna las capas intermedias hasta 288–352 expertos, con una media de 384 expertos por capa. El cabezal de borrador MTP mantiene los 512 expertos completos, lo que preserva la velocidad de aceptación del borrador (2.40x con profundidad 3, idéntica al modelo sin podar).

Los tensores de expertos supervivientes conservan su formato nativo 4-bit MXFP4 sin recuantizar, y el tronco usa cuantización 4-bit afín. La poda se realizó mediante REAP (Reap the Experts Accelerated Pruning), una técnica de poda de MoE; la información disponible no detalla el dataset de calibración ni el proceso de entrenamiento posterior del modelo base (no se reportan datos sobre tokens de entrenamiento, composición del dataset, RLHF ni DPO en la información proporcionada).

El modelo incorpora decodificación especulativa integrada mediante MTP y soporta el borrador en árbol sin pérdida `DFlash2-Code`. El runtime chonkmetal lee automáticamente los recuentos de expertos por capa desde `config.json`, lo que hace viable la poda no uniforme.

## Capacidades

- Generación de texto en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Razonamiento y generación de código, con soporte de edición de código verificada en pruebas de código (4/4).
- Decodificación especulativa mediante el cabezal MTP integrado (profundidad 3, aceptación 2.40x) y drafting en árbol sin pérdida con DFlash2-Code.
- Contexto largo real: verificado hasta 512K tokens con recuperación multi-needle exacta 12/12.
- Caché de prefijo eficiente: restauración de prefijo en disco L2 en 75–100 ms, fork de prefijo GPU con copia cero en 0.32 ms y tasas de acierto de caché multi-turno del 99.4–99.7%.
- Ejecución en lotes paralelos (múltiples lanes) con buen escalado de throughput.
- Modo de razonamiento configurable (`reasoning_effort` bajo en las mediciones publicadas).
- No se menciona soporte explícito de tool calling, visión, audio ni agentes multietapa en la información disponible.

## Casos de uso

- Asistentes de código de contexto largo en Mac: la ventana de 512K tokens verificados y los 4/4 en pruebas de código permiten cargar repositorios completos y mantener conversaciones de edición sobre código nativo real.
- Edición de código asistida en local: con 205.9 tok/s en edición de código (8.86x acceleration) sobre M4 Max, es adecuado para iteraciones de refactorización en editores con integración MLX.
- Estaciones de trabajo de desarrollador en Apple Silicon de 48 GB: al caber en 48 GB con ~40.5 GB de RAM (incluida caché KV), habilita inferencia de un MoE de 95B en hardware de consumo profesional donde el modelo completo no cabe.
- Servidores de inferencia multiusuario en Mac: con 290.4 tok/s en 8 lanes y 259.3 tok/s en 4 lanes, puede atender varias conversaciones concurrentes mediante el runtime chonkmetal.
- Revisión y búsqueda sobre documentación técnica extensa: la recuperación exacta multineedle en 64K–512K y los 75–100 ms de restauración de prefijo son adecuados para consultas repetidas sobre corpus largos con caché de prefijo.
- Prototipado multilingüe: los diez idiomas soportados cubren escenarios de generación en en, fr, de, es, pt, it, ja, ko, ru y zh sin cambiar de modelo.
- Evaluación de técnicas de poda MoE en investigación: el checkpoint, junto con los builds Full 512, REAP-448 y REAP-384 de la misma colección, sirve para comparar el impacto de podas uniformes frente a flexibles.

## Benchmarks y rendimiento

Comparativa de calidad frente al modelo completo (512 expertos), según la información publicada:

| Métrica | REAP-384-Flex | REAP-448 | REAP-384 | Full 512 |
|---|---|---|---|---|
| Tamaño | 37.8 GiB | 43.2 GiB | 37.4 GiB | 49.0 GiB |
| RAM mínima de Mac | 48 GB | 64 GB | 48 GB | 64 GB |
| Acuerdo de tokens vs stock | 94.8% | 94.8% | 92.3% | 100.0% |
| Pruebas de código | 4/4 | 4/4 | 3/4 | 4/4 |
| KL | 0.0193 | no disponible | no disponible | 0 |

Rendimiento de referencia medido en Apple M4 Max (128 GB, 546 GB/s), con k=10 expertos activos por token, temperatura 0 y prefill en frío:

| Runtime | Formato | Coding solo | Edición de código | 4 lanes | 8 lanes | Prefill en frío (5K–31K) |
|---|---|---|---|---|---|---|
| chonkmetal + DFlash2-Code | Q4 MLX + DF2 | 151.5–181.7 tok/s (87.6 @ 16.7K) | 205.9 tok/s (8.86x) | 173.5 tok/s | 290.4 tok/s | 1,075–1,201 tok/s |
| chonkmetal (MTP-3, exacto sin pérdida) | Q4 MLX + MTP-3 | 122.6 tok/s (pico 135.6) | 205.9 tok/s (8.86x) | 259.3 tok/s (65.8/lane) | 290.4 tok/s (36.3/lane) | 1,075–1,201 tok/s |
| chonkmetal `--turbo` | Q4 MLX + SafeHighK | 138.8 tok/s (pico 153.8) | 210.9 tok/s (8.46x) | 246.7 tok/s (62.4/lane) | 308.4 tok/s (38.6/lane) | 1,075–1,201 tok/s |
| oMLX v0.8.8 | Q4 MLX + Lightning MTP | 100.7 tok/s | 129.7 tok/s | 118.6 tok/s (32.1/lane) | 171.2 tok/s (23.5/lane) | 622–683 tok/s |
| llama.cpp | Q8_0 GGUF + MTP-3 | 57.4 tok/s (2.60x) | no disponible | 76.8 tok/s | 100.4 tok/s | ~310 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 37.8 GiB de descarga; ~40.5 GB de RAM con caché KV; éxito reportado en Macs de 48 GB y margen amplio en 64 GB o más.
- GPU recomendadas: Apple Silicon de gama alta; las mediciones se realizaron en Apple M4 Max de 128 GB (546 GB/s). No compatible de forma nativa con GPU NVIDIA o AMD, al ser formato MLX.
- Cabe en GPU de consumo: cabe en Apple Silicon de 48 GB (Mac Studio/MacBook Pro con chip Max/Ultra de 48 GB o más); el modelo completo de 49 GiB requiere 64 GB.
- Opciones de despliegue: chonkmetal (runtime recomendado, lee recuentos de expertos por capa automáticamente); oMLX y mlx-lm solo con los builds uniformes REAP-448 o REAP-384 de la colección; llama.cpp únicamente en GGUF (no aplicable a este build MLX).
- Latencia y throughput: 122.6–181.7 tok/s en coding solo según runtime y drafting; 205.9 tok/s en edición de código; hasta 290.4 tok/s en 8 lanes; prefill en frío de 1,075–1,201 tok/s. Expansión de contexto verificada: 523,321 tokens con 63.0 GB de RAM total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| REAP-384-Flex (este build) | 95B totales / 7B activos (podado a ~384 expertos/layer) | hasta 512K verificados | mistral-5-ecosystem-open-weight-license | MLX, solo chonkmetal | 94.8% de acuerdo, 4/4 código, 181.7 tok/s solo en M4 Max |
| REAP-448 | 95B / 7B (448 expertos/layer) | no disponible | misma licencia | MLX: oMLX, mlx-lm, chonkmetal | 94.8% de acuerdo, 4/4 código |
| REAP-384 | 95B / 7B (384 expertos/layer) | no disponible | misma licencia | MLX: oMLX, mlx-lm, chonkmetal | 92.3% de acuerdo, 3/4 código |
| Full 512 (sin podar, Q4 MLX) | 95B / 7B (512 expertos/layer) | hasta 512K | misma licencia | MLX: oMLX, mlx-lm, chonkmetal | 100% de acuerdo, 4/4 código |
| oMLX v0.8.8 sobre el mismo Q4 MLX | 95B / 7B | no disponible | no disponible | runtime alternativo | 100.7–171.2 tok/s según carga |

La comparativa se limita a los builds del mismo modelo base y a runtimes; no se han identificado en la información disponible modelos alternativos de terceros con los que contrastar.

## Limitaciones y advertencias

- La poda REAP es irreversible: los expertos eliminados no se pueden recuperar; aunque el acuerdo es del 94.8%, existe una deriva de calidad frente al modelo de 512 expertos (KL 0.0193).
- Compatibilidad limitada de runtime: este build flexible solo funciona con chonkmetal; oMLX y mlx-lm no leen recuentos de expertos distintos por capa y fallarán o requieren los builds uniformes REAP-448/REAP-384.
- Plataforma exclusiva Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA o AMD sin conversión previa y sin soporte de la poda flexible.
- Riesgo de alucinación: no se reportan tasas de alucinación; como modelo de lenguaje de gran tamaño basado en MoE podado, debe asumirse el riesgo habitual y validarse en producción.
- Sesgos: no se documentan evaluaciones de sesgo o seguridad en la información disponible.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiqueta `other`); es necesario revisar `LICENSE.md` ante cualquier uso comercial, ya que no es una licencia estándar permisiva.
- Recuento de parámetros no verificado en este build; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La versión `--turbo` de chonkmetal introduce una ligera aproximación en el drafting, frente al modo por defecto completamente exacto.
- El contexto largo se ha verificado en el build Full 512; las pruebas de 512K reportadas corresponden a chonkmetal sobre el modelo sin podar, no específicamente a este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
- Colección Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Build Full 512: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Build REAP-448: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Build REAP-384: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Borrador DFlash2-Code: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
