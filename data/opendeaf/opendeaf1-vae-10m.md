# OpenDeaf/OpenDeaf1-VAE-10M

## Resumen

OpenDeaf1-VAE-10M es un autoencoder variacional (VAE) de movimiento 3D con arquitectura part-factorizada y 9.696.205 parámetros, desarrollado por OpenDeaf. Convierte latentes continuos de 112 dimensiones en cinemática completa de lengua de signos a 30 FPS: rotaciones 6D (`rot6d`) de un esqueleto de 55 huesos (tronco, brazos y cadenas articuladas de dedos), 52 blendshapes faciales ARKit y trayectoria de raíz (`root_xyz`). No es un modelo de lenguaje, sino un códec de movimiento pensado para decodificar las salidas de un modelo generativo mayor (OpenDeaf1-Motion-32M-Fast).

Su relevancia práctica está en el despliegue en Apple Silicon: se distribuye como `MotionVAEDecode.mlpackage` (20,5 MB, CoreML en `FLOAT32`) y decodifica 90 fotogramas (3,0 s a 30 FPS) en 6,17 ms con 0 NaN. Está orientado a aplicaciones de accesibilidad para personas sordas, concretamente a lengua de signos de Hong Kong (HKSL), con soporte declarado de cantonés (`yue`), chino (`zh`) e inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de movimiento 3D part-factorizado (6 grupos: raíz, columna/torso/cabeza, brazo izquierdo, brazo derecho, dedos articulados, blendshapes faciales) |
| Parametros totales | 9.696.205 (aproximadamente 10M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana temporal de ejemplo de 90 fotogramas (3,0 s a 30 FPS) |
| Tipos de cuantizacion | No disponible; el artefacto CoreML usa `FLOAT32` en cómputo |
| Idiomas soportados | `yue` (cantonés), `zh` (chino), `en` (inglés) |
| Licencia | `apache-2.0-code-with-upstream-dataset-provenance` (código Apache-2.0; procedencia del dataset upstream con licencias propias) |
| Formato de pesos | CoreML (`MotionVAEDecode.mlpackage`, 20,5 MB) y `safetensors` |

## Arquitectura y entrenamiento

El decodificador está dividido en seis grupos de cinemática independientes: trayectoria de raíz (`root_xyz`), orientación de columna, torso y cabeza, brazo y muñeca izquierdos (`rot6d`), brazo y muñeca derechos (`rot6d`), dedos articulados de ambas manos (55 huesos en `rot6d`) y 52 blendshapes faciales ARKit (cejas, mirada, movimiento de boca). La entrada es un latente continuo de 112 dimensiones por fotograma temporal, generado por OpenDeaf1-Motion-32M-Fast, y la salida es un flujo de movimiento binario `.od3m` a 30 FPS compatible con Blender, VRM y RealityKit.

El entrenamiento utiliza datasets upstream de lengua de signos en 3D con licencias propias (por ejemplo, SignVerse-2M bajo CC BY-NC 4.0). La model card no detalla el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO; esos datos no están disponibles. Sí documenta dos correcciones de ingeniería relevantes para el export a CoreML: forzar cómputo `FLOAT32` en `MotionVAEDecode.mlpackage` para que la ortonormalización Gram-Schmidt/Rodrigues de `rot6d` no desborde a `NaN` (a diferencia de `MotionCFMStep.mlpackage`, que usa `FLOAT16`), y eliminar entradas de longitud cero `(1, 90, 0)` del grafo FX de PyTorch 2.16 para que el `slice_by_index` de CoreML MIL no infle los 52 blendshapes faciales a 53.

## Capacidades

- Decodificación de latentes de movimiento 3D continuos (112-D) a cinemática esquelética completa a 30 FPS.
- Salida de esqueleto de 55 huesos en rotaciones 6D (`rot6d`) más trayectoria de raíz (`root_xyz`).
- Salida facial de 52 blendshapes ARKit con forma exacta `(1, T, 52)`.
- Codificación y decodificación de movimiento para lengua de signos (HKSL) con gramática facial y movimiento de boca.
- Compatibilidad con pipelines de animación 3D: Blender, VRM y RealityKit, mediante el formato `.od3m`.
- Ejecución nativa en Apple Silicon vía CoreML, con paridad numérica verificada frente a PyTorch.
- Soporte declarado de cantonés, chino e inglés a nivel de pipeline multilingüe.
- No es un modelo de texto: no genera lenguaje natural, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- **Avatares de lengua de signos en tiempo real en dispositivos Apple**: el decodificador CoreML procesa 90 fotogramas en 6,17 ms, lo que permite animar un avatar 3D a 30 FPS en un Mac o iPhone con Apple Silicon sin latencia perceptible, integrándolo en apps de accesibilidad.
- **Generación de intérpretes virtuales de HKSL**: combinado con el modelo generativo OpenDeaf1-Motion-32M-Fast, traduce texto o voz a movimiento signado con manos articuladas y expresión facial, útil en servicios públicos y atención al ciudadano en Hong Kong.
- **Producción de contenido animado en Blender**: el flujo `.od3m` se importa directamente en Blender para previsualizar y renderizar clips de lengua de signos de 3 segundos, acelerando la creación de material educativo signado.
- **Integración en motores de realidad aumentada y VRM**: la salida `rot6d` y los blendshapes ARKit encajan con rigs estándar de VRM y RealityKit, lo que permite reutilizar avatares existentes en aplicaciones de comunicación aumentativa.
- **Investigación en reconocimiento y síntesis de lengua de signos**: el espacio latente de 112 dimensiones sirve como representación compacta para entrenar modelos de traducción signo-texto o texto-signo sin manejar directamente las 55 articulaciones.
- **Evaluación de gramática facial signada**: los 52 canales ARKit permiten estudiar y validar marcadores no manuales (cejas, mirada, boca) en corpus de HKSL, con la advertencia de que la validación perceptiva por la comunidad sorda está pendiente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por terceros, `verified: false`):

| Metrica | Valor |
|---|---|
| Root XYZ Max Abs Diff (paridad PyTorch ↔ CoreML, 90 fotogramas) | 0,000058 |
| 55-Bone rot6d Max Abs Diff | 0,008 |
| 52 ARKit Blendshapes Max Abs Diff | 0,00039 |
| CoreML Decode Latency (90 fotogramas, ms) | 6,17 |
| Autocolisión extremo a extremo (con 32M CFM) | 0,0 mm |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: no aplica en el sentido habitual; el artefacto CoreML ocupa 20,5 MB y el modelo tiene 9,7M de parámetros, por lo que cabe holgadamente en memoria unificada de cualquier dispositivo Apple Silicon.
- **GPU recomendadas**: Apple Silicon (M1 o superior) con CoreML; el rendimiento de 6,17 ms por 90 fotogramas está medido en Apple Silicon con cómputo `FLOAT32`.
- **Consumer GPU**: sí, cualquier Mac con chip de la serie M; en GPU NVIDIA o AMD no hay ruta CoreML documentada, aunque el modelo puede ejecutarse en PyTorch con el SDK `opendeaf`.
- **Opciones de despliegue**: CoreML (`MotionVAEDecode.mlpackage`) en macOS/iOS y el SDK de Python `opendeaf` (`OpenDeafModel.load_vae`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 6,17 ms para 90 fotogramas (3,0 s de clip a 30 FPS) en Apple Silicon; el throughput equivalente es de aproximadamente 14.600 fotogramas por segundo en decodificación.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de códecs de movimiento 3D para lengua de signos en la documentación proporcionada. Los datos de referencia disponibles son únicamente los del propio OpenDeaf1-VAE-10M frente a su contraparte PyTorch en paridad numérica.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenDeaf1-VAE-10M | 9,7M | 90 fotogramas (3,0 s a 30 FPS) | Apache-2.0 en código, procedencia upstream | Hugging Face, CoreML |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Validación humana pendiente**: la model card declara `"human_or_deaf_validation": false`; la reconstrucción del códec y la paridad numérica CoreML están verificadas, pero la evaluación perceptiva por la comunidad sorda de las formas de mano y la gramática facial está abierta en https://opendeaf.ai/eval/.
- **Precisión en formas de mano densas**: la precisión de la flexión de dedos relativa a la muñeca en configuraciones manuales densas sigue en refinamiento con retroalimentación de signantes nativos sordos de Hong Kong.
- **Licencia y procedencia**: el código es Apache-2.0, pero los datasets upstream de entrenamiento tienen licencias propias (SignVerse-2M, CC BY-NC 4.0), lo que puede restringir la redistribución comercial de los pesos preentrenados; hay que revisar el manifiesto de procedencia por ítem antes de un uso comercial.
- **Alcance limitado a lengua de signos**: el modelo no genera texto ni lenguaje natural; su uso fuera de cinemática 3D y animación de avatares no está soportado.
- **Dependencia de plataforma**: la ruta optimizada CoreML está atada a Apple Silicon; en otras plataformas hay que usar PyTorch y no hay latencias publicadas.
- **Riesgo de artefactos numéricos**: el cómputo `FLOAT32` es obligatorio para evitar `NaN` en la ortonormalización `rot6d`; usar `FLOAT16` puede degradar la salida.
- **Idiomas**: solo se declaran cantonés, chino e inglés; no hay evidencia de generalización a otras lenguas de signos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-VAE-10M
- Página de evaluación y retroalimentación de la comunidad sorda: https://opendeaf.ai/eval/
- Licencia y guardrails empresariales: https://opendeaf.ai/enterprise/#guardrails
