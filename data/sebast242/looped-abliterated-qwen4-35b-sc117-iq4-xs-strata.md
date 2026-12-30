# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA

## Resumen

LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA es un paquete de inferencia local para Windows construido sobre el modelo Qwen4-35B-A3B en su versión "abliterated" de SC117, cuantizada en UD-IQ4_XS y adaptada para el runtime Strata 0.2.45. Lo publica el usuario sebast242 y combina tres piezas ajenas entre sí: los pesos abliterated de SC117 (que eliminan comportamientos de rechazo mediante un trasplante de tensores), el adaptador Strata Loop (que ejecuta de forma recurrente las capas centrales del modelo) y un kit de instalación que prepara los ficheros, instala el motor CUDA 13 y genera un perfil de conexión local.

El modelo base es Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos. Esta ficha cubre la variante cuantizada en GGUF de dos shards (32,0 GB en total) que se sirve a través de una API local compatible con OpenAI en el puerto 8194.

Su relevancia práctica es acotada pero concreta: permite ejecutar un modelo MoE de 35B en una GPU de consumo de 16 GB (por ejemplo, una RTX 5070 Ti) con soporte de contexto superior a 120.000 tokens, decodificación especulativa y un modo de bucle recurrente que multiplica el cómputo por capas sin recargar los pesos. No es un modelo nuevo entrenado, sino una distribución empaquetada para un escenario muy específico: inferencia local en Windows con CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con bucle recurrente opcional sobre las capas centrales mediante el adaptador Strata Loop |
| Parametros totales | 35B (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3B (heredados de Qwen4-35B-A3B) |
| Longitud de contexto | 121.856 tokens configurados; benchmarks ejecutados con ventana de 138.240 tokens |
| Tipos de cuantizacion | UD-IQ4_XS (única publicada en esta variante) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, 32,0 GB / 29,8 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer con mezcla de expertos de 35B totales y 3B activos. La capa adicional que introduce esta distribución es el adaptador Strata Loop, que aplica inferencia recurrente sobre las capas nucleares del modelo con tres pasadas (T=3) por defecto, además de modos ×2 y ×1 nativos. Se acompaña de borrador especulativo (speculative drafting) con pesos MTP actualizados de la revisión fijada del modelo; el instalador v1.3 exige un mínimo de `--spec 2` en modo ×1 nativo.

Los pesos han sido modificados por SC117 mediante su método de trasplante de tensores P3 orientado a eliminar la conducta aprendida de rechazo ("abliteration"). Su auditoría reporta 78 tensores modificados y 834 sin cambios, con una KLD macroscópica de 0,040446 frente a la cuantización oficial correspondiente en UD-IQ4_XS. Esos datos son mediciones del autor upstream, no una evaluación independiente del conjunto Loop.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto en el "camino Qwen4 solo texto" del runtime Strata (esta distribución no expone capacidades multimodales).
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B, sujetos a la degradación introducida por la cuantización IQ4_XS y la abliteración.
- Ejecución en modo de pasada única (×1), doble (×2) y triple (×3) mediante el adaptador Loop, con mayor profundidad de cómputo en las capas centrales.
- Decodificación especulativa con pesos MTP incluidos en el kit (mínimo `--spec 2` en modo ×1).
- Servidor local compatible con la API OpenAI en `http://127.0.0.1:8194/v1`, consumible por cualquier cliente que hable ese protocolo.
- Ventana de contexto configurable superior a 120.000 tokens, con verificación de GPU realizada a 12.699 tokens sin caché y contexto configurado de 121.856.
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Inferencia local en estación de trabajo Windows: el kit permite desplegar un MoE de 35B en una GPU de 16 GB sin salir del entorno local, algo útil cuando los datos no pueden enviarse a servicios en la nube.
- Análisis de documentos largos: con más de 120.000 tokens de contexto configurados, el modelo puede cargar contratos, informes técnicos o repositorios completos en una sola ventana.
- Generación de código asistida en un IDE local: el servidor compatible con OpenAI permite conectarlo a clientes de completado y chat sin depender de API externas.
- Experimentación con decodificación especulativa y bucle recurrente: la combinación de pesos MTP y adaptador Loop permite medir el equilibrio entre velocidad (129,7 tok/s en ×1) y profundidad de cómputo (×2 y ×3) sobre hardware de consumo.
- Evaluación de técnicas de abliteración: investigadores pueden comparar el comportamiento de los pesos SC117 frente a la cuantización oficial usando la métrica KLD reportada como referencia.
- Sustitución de API local en prototipos: al exponer el mismo contrato que OpenAI en el puerto 8194, cualquier aplicación existente puede redirigirse al servidor local cambiando la URL base y el identificador de modelo.
- Despliegue offline en entornos con CUDA 13: el instalador comprueba los hashes SHA-256 de los ficheros descargados, lo que aporta trazabilidad en entornos sin acceso a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones de inferencia propias:

| Pasadas | Lectura (tok/s) | Generación (tok/s) | RAM (GiB) |
|---|---:|---:|---:|
| ×1 | 6.006,3 | 129,7 | 23,4 |
| ×2 | 4.053,5 | 90,9 | 24,6 |

Entorno de medida: RTX 5070 Ti (16 GB VRAM), 32 GB de RAM, Windows, Strata 0.2.45, motor 0.1.97, modo XHigh y ventana de contexto de 138.240 tokens. No se proporcionan datos para el modo ×3. El autor indica que la verificación de GPU con el motor 0.1.97 se realizó con 12.699 tokens sin caché en ×1 y ×3, y que el plan de lanzamiento ×2 se verificó pero no garantiza estabilidad en ventana completa.

## Requisitos de hardware

- VRAM: el modelo en UD-IQ4_XS son dos shards GGUF de 32,0 GB en total; en la configuración medida se usa una GPU de 16 GB VRAM junto con 32 GB de RAM del sistema (consumo de 23,4–24,6 GiB de RAM). La memoria compartida entre VRAM y RAM es necesaria.
- GPU: se ha probado una RTX 5070 Ti de 16 GB. Requiere controlador compatible con CUDA 13. No se documentan pruebas en A100, H100 ni RTX 4090.
- Almacenamiento: alrededor de 65 GB libres en SSD para una instalación nueva, incluyendo peso, motor, adaptador y ficheros preparados.
- Sistema operativo: Windows de 64 bits; el kit está diseñado específicamente para ese entorno, aunque el servidor admite clientes externos.
- Despliegue: motor Strata 0.2.45 (Control 0.1.97 y motor CUDA 13 q4-lite 0.1.97) mediante `INSTALL.cmd` y `START.cmd`, o bien a través de la aplicación ShaetherLm 1.8.0. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta distribución concreta.
- Rendimiento: hasta 129,7 tok/s de generación y 6.006,3 tok/s de lectura en modo ×1; 90,9 tok/s de generación en modo ×2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | 35B totales / 3B activos | 121.856 tokens configurados | GGUF UD-IQ4_XS | Apache 2.0 | Abliterado + bucle Strata, solo Windows/CUDA 13 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (repositorio oficial) | Apache 2.0 | Modelo base sin abliterar ni empaquetar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | GGUF UD-IQ4_XS | no disponible | Pesos abliterated sin adaptador Loop |

La comparación con otros modelos de la misma categoría fuera del ecosistema Qwen4 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La abliteración no garantiza que el modelo deje de rechazar peticiones: el propio autor advierte de que los datos de KLD no establecen que todas las capacidades permanezcan intactas ni que toda solicitud evite un rechazo.
- La cuantización UD-IQ4_XS degrada la precisión respecto a los pesos originales; la KLD macroscópica reportada es de 0,040446.
- La estabilidad en ventana completa no está garantizada en el modo ×2: solo se verificó el plan de lanzamiento.
- El kit es específico de Windows de 64 bits y CUDA 13; no se documenta soporte en Linux ni en GPU no NVIDIA.
- Requiere unos 65 GB de SSD libres y al menos 32 GB de RAM del sistema en la configuración probada, además de una GPU de 16 GB.
- El tamaño del repositorio en Hugging Face es de 0,0 GB, por lo que los pesos no están alojados en esta página y deben descargarse mediante el instalador y sus enlaces de GitHub.
- No se documentan idiomas soportados ni el comportamiento multilingüe tras la cuantización y la abliteración.
- Las únicas mediciones de rendimiento disponibles son las publicadas por el autor en su propio hardware; no hay evaluación independiente.
- No se especifica si el adaptador Loop o el motor Strata modifican los términos de la licencia Apache 2.0 del modelo base.

## Enlaces

- [Página del modelo en Hugging Face](https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Revisión fuente de SC117 con el método y los resultados](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/a12118c9f9bdc8eb20f02122acd881a3762b2abe)
- [Release de ShaetherLm 1.8.0 en GitHub](https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.8.0)
- [SHA-256 del kit de Windows v1.3](https://github.com/sebast242-creator/ShaetherLm/releases/download/1.8.0/ShaetherLm_Strata_Qwen4-35B-A3B-abliterated-UD-IQ4_XS_LOOPED_Windows_Kit_v1.3.zip.sha)
- [Guía del kit de Windows para Strata](https://github.com/sebast242-creator/Qwen4-35B-A3B-Abliterated-UD-IQ4_XS-for-Strata-on-Windows)
- [Demo de ShaetherLm en Hugging Face Spaces](https://huggingface.co/spaces/sebast242/ShaetherLm)
- [Benchmark ×1 en formato imagen](https://raw.githubusercontent.com/sebast242-creator/ShaetherLm/efc831f056f4915bf6d13d5b8f6a9a26da0674de/benchmarks/qwen4-35b/iq4-xs-x1.png)
- [Benchmark ×2 en formato imagen](https://raw.githubusercontent.com/sebast242-creator/ShaetherLm/efc831f056f4915bf6d13d5b8f6a9a26da0674de/benchmarks/qwen4-35b/iq4-xs-x2.png)
