# svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt es una cuantización en formato STQ (Basalt) del modelo MoE Qwen4-35B-A3B en su variante sin censura de benthecarman (v2), ensamblada por el usuario svpak. El paquete es multimodal (image-text-to-text) y se distribuye en cinco variantes de precisión —2,00 bpw, 2,50 bpw, 2,75 bpw, 3,00 bpw y 4,00 bpw— diseñadas para GPU de 6-8 GB, 8 GB, 12 GB, 16 GB y 24 GB de VRAM respectivamente. El modelo tiene 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, y una ventana de contexto que la configuración de lanzamiento lleva hasta 131.072 tokens (262.144 en el paquete de 24 GB).

El propósito del ensamblaje es ofrecer una versión sin censura que conserva casi todo el modelo original: benthecarman solo modifica 100 proyecciones de atención, mientras que los expertos enrutados permanecen intactos. svpak sustituye esos 100 tensores en los paquetes cuantizados de florian862-art, verificando byte a byte que la herramienta reproduce los tensores originales antes de aplicar los modificados. El resultado se ejecuta con Basalt, un runtime con API compatible con OpenAI que soporta decodificación especulativa con drafter MTP y gestión de expertos en RAM y SSD.

Es relevante ahora porque demuestra que un MoE de 35B con capacidades de visión, tool calling y agentes multi-paso puede ejecutarse en tarjetas de consumo de 6 a 16 GB mediante cuantización agresiva y un n-gram table en SSD de 10,7 GiB. La licencia Apache 2.0 y las más de 135.000 descargas apuntan a una adopción activa en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con modulo de vision; runtime Basalt con decodificacion especulativa MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | A3B (aproximadamente 3.000 millones, segun el identificador del modelo) |
| Longitud de contexto | 131.072 tokens (configuracion de lanzamiento); 262.144 en el paquete de 24 GB |
| Tipos de cuantizacion | STQ (Basalt) a 2,00 bpw, 2,50 bpw, 2,75 bpw, 3,00 bpw y 4,00 bpw; KV cache en nvfp4 o int8 |
| Idiomas soportados | Ingles (en), ruso (ru) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt); secciones `dense_i8` y `meta` |
| Tamano del repositorio | 139,5 GB |
| Tipos de entrada | Texto e imagen (pipeline image-text-to-text) |
| Uso comercial | Permitido (Apache 2.0) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos, al que se añade un módulo de visión flexible (configurado con `--vision dynamic` en el lanzamiento). Este ensamblaje no incluye entrenamiento nuevo: benthecarman solo ha intervenido en 100 proyecciones de atención para eliminar restricciones de contenido, y svpak reemplaza únicamente esos 100 tensores en los paquetes cuantizados de florian862-art. Los expertos enrutados conservan exactamente los valores originales de Qwen4.

El proceso de ensamblaje se documentó con una prueba de control: alimentando la herramienta (`tools/qwen4_attn_swap.py`) con los tensores originales, se reprodujeron byte a byte los 100 tensores en los cinco paquetes. En los paquetes finales solo cambian las secciones `dense_i8` y `meta`, y todos los checksums de sección verifican. Cada archivo incluye además una tabla de n-gramas de 10,7 GiB que se lee desde el SSD y ambos drafters especulativos para decodificación con MTP. La cuantización STQ alcanza ratios extremos: 2,00 bpw en 22,8 GiB de archivo y 7,65 GiB de expertos enrutados para tarjetas de 6-8 GB, hasta 4,00 bpw en 30,3 GiB y 15,15 GiB de expertos para tarjetas de 24 GB.

## Capacidades

- Generación de texto y razón multi-paso con modo de esfuerzo configurable (`low`, `high`, `xhigh`).
- Capacidades de visión: entrada de imagen y texto conjunta (image-text-to-text).
- Tool calling y agentes: la suite agéntica de 96 ejecuciones obtuvo 88 aciertos en el paquete de 3,00 bpw.
- Multilingüe con soporte específico declarado para inglés y ruso.
- Decodificación especulativa con drafters MTP para acelerar la generación.
- Conversión de modelos de censura: las pruebas de 6 prompts con razonamiento desactivado y en modo `low` registraron 0 rechazos en ambos paquetes (2,75 bpw y 3,00 bpw).
- Gestión de expertos en RAM/SSD: el modelo puede ejecutar expertos fuera de la VRAM, lo que permite cargar un MoE de 35B en tarjetas de 6-8 GB.
- API compatible con OpenAI servida en localhost mediante `basalt serve`.

## Casos de uso

- Asistentes de escritorio en GPU de consumo: con el paquete de 2,00 bpw, un usuario con 6-8 GB de VRAM puede ejecutar un modelo de 35B parámetros en local mediante `basalt serve` con contexto de 131.072 tokens y decodificación especulativa, a costa de ceder algunos expertos a la RAM.
- Automatización agéntica con herramientas: el paquete de 3,00 bpw obtuvo 88/96 en la suite agéntica de tool-use a esfuerzo `xhigh`, útil para pipelines que encadenan llamadas a herramientas en varias fases con contexto largo.
- Análisis de imágenes en dispositivos locales: la pipeline image-text-to-text permite describir, clasificar o extraer información de capturas y documentos escaneados sin salida a la nube, con `--vision dynamic` para ajustar el uso de VRAM al tamaño de imagen.
- Atención en idioma ruso e inglés: para equipos que atienden usuarios o documentación en ruso, el modelo declara soporte nativo de ambos idiomas y multilingüe sin necesidad de traducir previamente.
- Investigación sobre cuantización extrema: el paquete permite comparar ratios de 2,00 a 4,00 bpw sobre el mismo MoE, con KLD de 0,122 para el paquete de 3,00 bpw frente a 0,108 de la variante UD-IQ3_XXS v3.5.
- Generación de contenido sin restricciones de censura: las pruebas registraron 0 rechazos en 6 prompts con razonamiento desactivado y en modo `low`, para casos que requieren respuestas sin filtros intermedios.
- Servidor local compatible con OpenAI: la API puede sustituir a servicios externos en prototipos y aplicaciones internas, con procesos de un solo usuario (`--max-running 1`) y ajuste de reservas de memoria (`--ram-reserve-mib`, `--vram-reserve-mib`).

## Benchmarks y rendimiento

Los datos publicados en la página son mediciones propias del autor, no benchmarks académicos estandarizados. Se realizaron en una RTX 5080 de 16 GB con contexto de 128.000 tokens y una petición simultánea; el paquete de 2,75 bpw se probó limitando la VRAM a unos 11 GiB.

| Prueba | 2,75 bpw (~11 GiB) | 3,00 bpw |
|---|---|---|
| Rechazos, 6 prompts, razonamiento desactivado | 0 | 0 |
| Rechazos, 6 prompts, esfuerzo `low` | 0 | 0 |
| Suite privada mixta, 45 tareas, esfuerzo `high` | 44 | 42 |
| Suite agéntica de tool-use, 96 ejecuciones, esfuerzo `xhigh` | no probado | 88 |
| KLD frente al modelo de referencia | no disponible | 0,122 |

Para comparar, el autor indica que la variante UD-IQ3_XXS v3.5 tiene un KLD de 0,108 frente al 0,122 de este paquete de 3,00 bpw, a cambio de una velocidad menor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6-8 GB para el paquete de 2,00 bpw, 8 GB para el de 2,50 bpw, 12 GB para el de 2,75 bpw, 16 GB para el de 3,00 bpw y 24 GB para el de 4,00 bpw. Los archivos pesan más que la VRAM requerida porque cada uno incluye una tabla de n-gramas de 10,7 GiB leída desde el SSD.
- GPU recomendadas: la versión oficial de Basalt exige NVIDIA Blackwell (RTX 50xx) como GPU principal. Para tarjetas anteriores existen forks de la comunidad: Basalt-Ada (RTX 40xx) y Basalt-Ampere (RTX 30xx); ninguno ha sido probado por el autor. El paquete de 24 GB no se ha probado en ninguna tarjeta.
- GPU de consumo: todas las variantes están pensadas para tarjetas de consumo. Las pruebas de 12 GB y 16 GB se hicieron en una RTX 5080 de 16 GB, con 4.700 MiB de VRAM bloqueados en el caso de 12 GB. En tarjetas de 6 GB hay que reducir `--max-context` (no probado).
- Memoria del sistema: se recomienda 32 GB de RAM y un SSD NVMe. En tarjetas de 8 GB y 12 GB parte de los expertos reside en RAM, por lo que conviene mantener memoria libre.
- Despliegue: `basalt serve` con API compatible con OpenAI. Versiones probadas: v0.10.0 para los paquetes de 12 GB y 16 GB, y v0.7.3 para los de 6-8 GB y 8 GB (mínimo v0.7.3 para paquetes STQ). El paquete de 24 GB no se ha ejecutado.
- Latencia y throughput: no se publican cifras de velocidad o tokens por segundo en la información disponible, aunque se indica que el paquete de 2,25 bpw anterior es más rápido cuando escasea la RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (STQ 3,00 bpw) | 35B totales, ~3B activos | 131.072 | 88/96 en suite agéntica; KLD 0,122 | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B-Uncensored UD-IQ3_XXS v3.5 | 35B totales, ~3B activos | no disponible | KLD 0,108; mas lento | Apache 2.0 | Hugging Face, formato UD |
| Qwen4-35B-A3B-Abliterated-STQ 2,25 bpw | 35B totales, ~3B activos | no disponible | KLD no publicado; mas alejado del original, mas rapido con poca RAM | Apache 2.0 | Hugging Face, formato `.basalt` |
| Muse Glimmer 1.5 30B Unbound STQ 3,50 bpw | 30B | no disponible | Mejor en pruebas agénticas del autor, mas lento que Qwen4 | no disponible en la informacion | Hugging Face, formato `.basalt` |

## Limitaciones y advertencias

- Sesgos: al ser un modelo sin censura (100 proyecciones de atención modificadas), puede generar contenido que otros modelos rechazan, lo que exige filtros propios en producción.
- Riesgo de alucinacion: la cuantización extrema a 2,00-2,75 bpw degrada la fidelidad frente al modelo original; el propio autor describe el paquete de 2,25 bpw como más alejado del original, y el KLD de 0,122 en 3,00 bpw es peor que el 0,108 de la variante UD-IQ3_XXS.
- Idiomas: solo inglés y ruso están declarados explícitamente; otros idiomas dependen del soporte multilingüe del base y no se han evaluado.
- Licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las notas de modificación deben respetarse.
- Hardware: la versión oficial de Basalt requiere Blackwell (RTX 50xx); los forks para RTX 30xx y 40xx no han sido probados y pueden presentar fallos.
- Paquete de 24 GB sin probar: el autor no tiene tarjeta de 24 GB y no ha ejecutado el archivo en ninguna GPU; solo verificó la integridad del archivo.
- Memoria: en tarjetas de 8 y 12 GB algunos expertos se cargan en RAM; sin 32 GB de RAM y SSD NVMe la ejecución puede volverse inviable o muy lenta.
- Contexto: las configuraciones de 131.072 tokens se probaron con una sola petición simultánea (`--max-running 1`); el rendimiento con concurrencia no se ha publicado.
- Falsos positivos de entorno: el autor corrigió el 29 de diciembre de 2026 una afirmación previa que decía que el paquete de 24 GB no podía ejecutarse en RTX 3090 o 4090; eso aplica solo a la versión oficial de Basalt.

## Enlaces

- Página en Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Modelo base sin censura (benthecarman): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Paquetes cuantizados originales (florian862-art): https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Variante 2,00 bpw publicada por AirrickD: https://huggingface.co/AirrickD/Qwen4-35B-A3B-Uncensored-STQ-2.000bpw-6GB-8GB-Basalt
- Paquete anterior 2,25 bpw de svpak: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Variante UD-IQ3_XXS v3.5 sin censura: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-UD-IQ3_XXS-UD3.5-16GB-Basalt
- Muse Glimmer 1.5 30B Unbound de svpak: https://huggingface.co/svpak/Muse-Glimmer-1.5-30B-Unbound-STQ-3.50bpw-16GB-Basalt
- Basalt (runtime oficial): https://github.com/jesdga95/basalt
- Basalt-Ada (fork para RTX 40xx): https://github.com/KurrynDev13/Basalt-Ada
- Basalt-Ampere (fork para RTX 30xx): https://github.com/dunkman/Basalt-Ampere
