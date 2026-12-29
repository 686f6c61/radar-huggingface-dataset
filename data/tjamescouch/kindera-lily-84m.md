# tjamescouch/kindera-lily-84m

## Resumen
Kindera Golden Lily 85.2M es un transformer multimodal de 85.208.832 parametros (84,58 M en el tronco causal BPE y 625 K en cabezas de proyeccion sensorial y motora) desarrollado por tjamescouch dentro de los proyectos Kindera y Hair Trigger. A diferencia de los modelos vision-language convencionales, integra tres modalidades adicionales al texto: vision retiniana 3D (una camara de ojo en primera persona de 62 grados que proyecta un vector de 384 canales con RGB, profundidad, relieve y saliencia), propiocepcion somatosensorial de 16 canales (postura de un avatar VRM de 52 huesos) y una salida motora premotora de 14 canales para gestos esqueleticos.

El modelo esta disenado para IA encarnada (embodied AI) ejecutada y entrenada en el navegador mediante WebGPU, con plasticidad online y consolidacion durante el sueno. Su contexto es de 512 tokens, cuatro veces mayor que el de la generacion 1 (128 tokens), y su tronco se destila desde un modelo mayor de 1,61 B parametros denominado Biggest-Lily mediante plegado de Haar, 2.000 pasos de KL con soft-logits y 400 pasos de GRPO de teoria de juegos.

Es relevante ahora porque demuestra un enfoque poco comun: modelos pequenos (84 M) con percepcion sensorial y motora integrada en la capa 0, distribuidos como pesos float32 en un archivo `.npz` de 325,1 MB y ejecutables sin instalacion en una pestana WebGPU, orientado a juegos 3D, simulacion y agentes encarnados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con fusion sensorial multimodal en capa 0 (vision, propiocepcion, motor, texto) |
| Parametros totales | 85.208.832 (84.583.680 tronco BPE + 625.152 cabezas vision/proprio/motor) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor menciona streaming de ~340 MB y un modelo ligero de 1,87 M para dispositivos con menos de 8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.npz` (96 tensores IEEE-754 float32, 325,1 MB) |

Geometria del tronco: 11 capas, dimension de modelo 768, 12 cabezas de atencion con dimension de cabeza 64, dimension FFN 3072, vocabulario BPE de 4096 tokens.

## Arquitectura y entrenamiento
La red se define en Selection Calculus (`.sel`), un lenguaje especifico del proyecto, y se compila a shaders WGSL de WebGPU mediante `sel2metal emit --target wgsl`. El bloque `sense0` inyecta en la capa 0 un vector visual de 384 dimensiones (`vision0.Wv` y `vision0.Wf`, forma `[384, 768]`) procedente de una camara estereo de 96x96 renderizada en WebGL y agrupada en 8x8x6 canales de RGB, profundidad, relieve y saliencia, junto con un vector de propiocepcion de 16 dimensiones (`proprio0.Wp` y `proprio0.Wf`, forma `[16, 768]`) que codifica respiracion, inclinacion de columna, pose de cabeza, mirada, codos, apertura de manos y error de prediccion. La salida motora (`motor0.Wm`, forma `[14, 768]`) combina activaciones residuales tempranas, medias y tardias para accionar 14 gestos esqueleticos sobre el avatar VRM.

El tronco causal BPE se obtuvo por destilacion desde el modelo de 1,61 B "Biggest-Lily" con plegado grueso por wavelets de Haar, 2.000 pasos de KL sobre soft-logits y 400 pasos de GRPO de teoria de juegos (fase 2). La generacion 1, solo texto, tenia 84.288.768 parametros y contexto de 128 tokens, y se conserva bajo la etiqueta Git `v1.0-gen1`. El entrenamiento y la inferencia se ejecutan en el navegador: las ecuaciones de paso con cache KV (`bpe_step.sel`) se compilan a WGSL, y la plasticidad online (`ΔW`) mas la consolidacion durante el sueno permiten actualizaciones en vivo sin servidor.

## Capacidades
- Generacion de texto causal con vocabulario BPE de 4096 tokens y contexto de 512 tokens.
- Percepcion visual 3D en primera persona: camara de ojo con campo de vision de 62 grados, alimentando RGB, profundidad, relieve y saliencia.
- Propiocepcion de avatar: 16 canales de husos musculares sobre un esqueleto VRM de 52 huesos.
- Control motor: 14 gestos esqueleticos mediante lectura premotora multicapa.
- Modelo predictivo visual y propioceptivo (cabezas `Wf` de forward model).
- Ejecucion y entrenamiento en navegador con WebGPU, sin instalacion.
- Plasticidad online (`ΔW`) y consolidacion durante el sueno.
- Soporte de modo de razonamiento con etiquetas think segun la model card (no se detalla en la informacion disponible).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles de forma explicita; el diseno encarnado sugiere control reactivo, no planificacion textual.

## Casos de uso
- Control de agentes en juegos 3D en el navegador: el modelo recibe la imagen del ojo de 96x96 y la propiocepcion del avatar y emite gestos motores, integrandose directamente en el bucle de render WebGL de Hair Trigger o Kindera sin backend servidor.
- Prototipado de IA encarnada en WebGPU: investigadores pueden probar la fusion sensorial en capa 0 y la plasticidad online en una pestana del navegador, con inferencia y entrenamiento en cliente.
- Demos educativas de vision y propiocepcion: el modelo sirve para explicar de forma tangible como se inyectan modalidades sensoriales en un transformer y como se leen salidas motoras.
- Simulacion de avatares VRM en dispositivos standalone: con menos de 8 GB de memoria, las apps cambian al modelo ligero de 1,87 M, permitiendo experimentar con control gestual en gafas VR.
- Investigacion en destilacion y escalado "sawtooth": el par Biggest-Lily 1,61 B / Lily 84 M y el proceso de plegado de Haar y GRPO sirven como caso de estudio reproducible.
- Juegos RTS y balistica combinada: el modelo actua como politica de bajo nivel para pilotos de drones y unidades en el escenario 3D de Hair Trigger.
- Experimentos de plasticidad online: la actualizacion `ΔW` en cliente permite estudiar aprendizaje continuo en entornos donde no se puede reentrenar en servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos completos ocupan 325,1 MB en float32 (96 tensores); el streaming de la app WebGPU es de ~340 MB.
- GPU recomendadas: no disponible de forma especifica; el autor menciona ejecucion en navegadores WebGPU, telefonos y visores VR standalone.
- Cabe en GPU de consumo: si, con margen amplio, al tratarse de un modelo de 84 M parametros y 325 MB en float32.
- Opciones de despliegue: WebGPU en navegador (Hair Trigger y Kindera); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que la libreria es `kindera` y los pesos son `.npz`, no GGUF ni safetensors.
- Latencia y throughput: no disponible. El autor indica que las apps comprueban `navigator.deviceMemory`, el heap de V8 y `maxBufferSize` antes de cargar, y que dispositivos con menos de 8 GB usan el modelo de 1,87 M para evitar cierres de pestana.

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la informacion disponible. Como referencia interna del propio proyecto, la generacion 1 (`v1.0-gen1`) tenia 84.288.768 parametros, 91 tensores float32 (337,2 MB), solo texto y contexto de 128 tokens, frente a los 85.208.832 parametros, 96 tensores (325,1 MB), tres modalidades sensoriales y contexto de 512 tokens de la generacion 2.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kindera Golden Lily 85.2M (gen 2) | 85.208.832 | 512 | Vision 3D + propiocepcion + motor + texto | MIT | Hugging Face (`tjamescouch/kindera-lily-84m`) |
| Kindera Golden Lily 84M (gen 1) | 84.288.768 | 128 | Texto | MIT | Etiqueta Git `v1.0-gen1` del mismo repo |
| Biggest-Lily (modelo fuente) | 1,61 B | no disponible | no disponible | no disponible | no disponible en la informacion |

## Limitaciones y advertencias
- Modelo de nicho: la arquitectura, el lenguaje `.sel` y la libreria `kindera` son especificos del autor; no hay soporte en ecosistemas estandar como transformers, vLLM o llama.cpp.
- Contexto muy corto (512 tokens), insuficiente para tareas de texto de largo alcance.
- Solo ingles; no se declara soporte multilingue.
- Vocabulario BPE pequeno (4096 tokens), lo que limita la calidad y cobertura del texto generado.
- Riesgo de alucinacion en generacion de texto no evaluado; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Sesgos: no disponible; no se documenta composicion del dataset de entrenamiento.
- Las capacidades sensoriales dependen de un pipeline de render concreto (camara 96x96, avatar VRM de 52 huesos, 14 gestos), por lo que no son transferibles a otros entornos sin adaptar las proyecciones.
- En dispositivos con menos de 8 GB de memoria las apps degradan al modelo de 1,87 M, con capacidades reducidas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces
- Hugging Face: https://huggingface.co/tjamescouch/kindera-lily-84m
- Repositorio Hair Trigger: https://github.com/tjamescouch/hair-trigger
- Repositorio Kindera: https://github.com/tjamescouch/kindera
- Demo Hair Trigger (modelo 84m): https://tjamescouch.github.io/hair-trigger/?model=84m
- Demo Kindera (modelo 84m): https://tjamescouch.github.io/kindera/?model=84m
- Checkpoint generacion 1: https://huggingface.co/tjamescouch/kindera-lily-84m/resolve/v1.0-gen1/golden_lily_84m_v1.npz
