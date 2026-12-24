# WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-all

## Resumen

Looped Qwen3.8-27B-Adapter-NInfer-all es un adaptador de 62,85M de parametros FP32 que convierte un checkpoint Qwen3.8-27B en un transformer con profundidad recurrente (looped transformer). Lo publica WaveCut, sobre el adaptador original de Jason Titus (sliderforthewin/Looped-Qwen3.8-27B), empaquetado como fichero `.ninfer` para el runtime NInfer-all. No contiene pesos base ni tokenizador: se acopla en tiempo de arranque con `--loop-adapter` a un artefacto Qwen3.8-27B de la misma geometria.

El adaptador hace que las capas 24-39 (el nucleo, core) se ejecuten tres veces por token: cada pasada posterior a la primera parte del estado que dejo la anterior y añade actualizaciones de bajo rango a sus proyecciones. Ademas aplica LoopCD-Hidden (arXiv:2610.02185) con omega 0,15 para extrapolar la ultima pasada a partir de la precedente. El objetivo es aumentar la profundidad efectiva de razonamiento con un coste de parametros minimo (0,2% del modelo base aproximadamente) en lugar de entrenar un modelo mayor.

Es relevante porque es un caso poco comun de adaptacion recurrente distribuida como overlay ligero y versionado, con soporte para bases cuantizadas muy agresivas (groupwise-int Q4/Q5, IQ3_S, ternarias PTQ1_0 y PQ2_0). Requiere exclusivamente NInfer-all 2026-11-30.2 o superior; NInfer estandar y versiones anteriores no leen el artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion Gated DeltaNet y capas de atencion; adaptador para profundidad recurrente (looped transformer) con LoopCD-Hidden |
| Parametros totales | Adaptador: 62,85M en FP32 (689 tensores). Modelo base: 27B |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible para el adaptador (el base admite groupwise-int Q4/Q5, IQ3_S, PTQ1_0 y PQ2_0) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Fichero `.ninfer` (251.566.080 bytes, 0,23 GiB); el adaptador original esta en safetensors (`v3.1/ckpt_200.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se compone de dos bloques. Por un lado, mixers de entrada y cruce entre pasadas de rango 128. Por otro, actualizaciones LoRA de rango 16 (alpha 32) sobre las proyecciones `qkv`, `a`, `b` y de salida de las capas Gated DeltaNet del nucleo, las proyecciones `q`, `k`, `v` y de salida de las capas de atencion, y `up`/`down` del MLP, todas con compuerta dependiente de la pasada. Se añaden ademas actualizaciones sin compuerta de rango 16 en las capas 40-51. En total, 689 tensores FP32.

En inferencia, el nucleo (capas 24-39) se recorre tres veces por token y, por defecto, se activa LoopCD-Hidden con omega 0,15 respecto a la pasada anterior. El adaptador conserva la torre de vision, el tokenizador, la cabeza MTP y los drafters del artefacto base (Qwen3.8-27B, z-lab DFlash2, cabeza de propuesta, o equivalentes en las variantes cuantizadas), de modo que la decodificacion especulativa sigue funcionando; sin `--loop-adapter`, el base se comporta como Qwen3.8-27B ordinario. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF, DPO o refuerzo por verificador.

## Capacidades

- Generacion de texto con profundidad recurrente: el nucleo se reejecuta tres veces por token, lo que permite razonamiento iterativo sobre estados intermedios.
- Razonamiento de multiples pasos: la combinacion de refresco recurrentes y LoopCD-Hidden esta orientada a tareas que se benefician de mayor computo por token.
- Generacion de codigo y tool calling: no se detallan de forma especifica en la model card; se heredan del base Qwen3.8-27B.
- Capacidad multimodal: el artefacto base conserva la torre de vision, aunque no se describe el uso concreto del adaptador sobre entradas de imagen.
- Decodificacion especulativa: compatible con las cabezas MTP y los drafters del base (MTP de Qwen, DFlash2, cabeza de propuesta).
- Multiples bases soportadas: Qwen3.8-27B oficial en groupwise-int, GSQ-RCO IQ3_S, Ternary Bonsai 2.5 27B (PTQ1_0 y PQ2_0) y Ternary Bonsai 2 27B.
- Etiquetas think: no se menciona en la informacion disponible si el adaptador altera el comportamiento del modo de razonamiento con etiquetas think del base.

## Casos de uso

- Razonamiento matemático con presupuesto ajustado: el bucle de tres pasadas sobre las capas 24-39 aumenta la profundidad efectiva sin sumar parametros, por lo que resulta adecuado para entornos donde el coste por token ya esta fijado y se quiere ganar calidad en problemas de varios pasos.
- Despliegue sobre modelos cuantizados a 3-4 bits en GPUs de gama media: el adaptador ocupa 0,23 GiB y funciona sobre bases IQ3_S o groupwise-int, lo que permite ejecutar un 27B "reforzado" en VRAM reducida.
- Evaluacion de investigacion sobre transformers recurrentes: servir de referencia reproducible para comparar profundidad fija frente a profundidad recurrente con LoopCD, gracias al adaptador original publicado en safetensors y a la receta de conversion incluida.
- Inferencia con decodificacion especulativa: al conservarse las cabezas MTP y los drafters del base, encaja en pipelines de baja latencia que ya aprovechan especulacion y quieren sumar pasadas adicionales.
- Experimentos de ablacion sobre el nucleo: permiten comparar capas 24-39 con una, dos o tres pasadas y con/sin LoopCD variando parametros del runtime, sin reentrenar.
- Servicio automatizado en produccion con planes de capacidad fijos: el coste de almacenamiento del overlay es minimo y, al estar bajo licencia MIT, se puede distribuir junto con el repositorio del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,23 GiB en disco (251.566.080 bytes) y 62,85M de parametros FP32, por lo que su huella en VRAM es despreciable frente a la del base de 27B.
- La VRAM total depende del artefacto base: 27B en grupo Q4/Q5, IQ3_S o formatos ternarios reduce significativamente el requisito, pero no se aportan cifras concretas en la model card.
- GPU recomendadas: no disponibles. No se especifican modelos validados; si se indica que la imagen Docker de NInfer-all usa CUDA 13.4 (CUDA 12.9 para Pascal y Volta).
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master`, version 2026-11-30.2 o superior), con releases en GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal/Volta). NInfer estandar no soporta el artefacto.
- Latencia y throughput: no disponibles. Cualitativamente, el bucle triplica la ejecucion de las capas 24-39 por token, lo que aumenta el coste por token respecto al base sin bucle.

## Comparativa con modelos similares

| Modelo | Parametros extra | Mecanismo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Looped Qwen3.8-27B-Adapter-NInfer-all (este) | 62,85M FP32 | Bucle x3 sobre capas 24-39 + LoopCD-Hidden | MIT | Solo NInfer-all |
| Looped Qwen3.8-27B (adapter base de Jason Titus) | 62,85M FP32 (v3.1.2) | Mismo mecanismo, sin empaquetado ninfer | No disponible en la informacion | Safetensors; requiere conversion |
| Qwen3.8-27B (base, sin bucle) | 27B | 1 pasada por token | No disponible | Varios artefactos NInfer-all publicados por WaveCut |

No se dispone en la informacion proporcionada de otros adaptadores recurrentes equivalentes para comparar con datos de rendimiento.

## Limitaciones y advertencias

- Compatibilidad estricta: NInfer estandar y versiones de NInfer-all anteriores a 2026-11-30.2 no leen el fichero `.ninfer`.
- El adaptador no incluye pesos base ni tokenizador; es imprescindible disponer de un artefacto Qwen3.8-27B compatible (oficial, IQ3_S, Ternary Bonsai 2.5 o Ternary Bonsai 2).
- El bucle triplica el computo de las capas 24-39 por token: mayor latencia y menor throughput que sin `--loop-adapter`.
- No hay datos publicados de sesgos, tasa de alucinacion, evaluacion multilingue ni de benchmarks en la informacion disponible; estas propiedades deben evaluarse sobre el modelo base.
- El hiperparametro omega de LoopCD-Hidden (por defecto 0,15) y el numero de pasadas influyen en el comportamiento; no se documenta sensibilidad ni rangos recomendados.
- La model card menciona peticiones de patrocinio y un contacto externo; se trata de contenido del autor, no de una recomendacion de la ficha.
- Licencia MIT en el adaptador; la licencia y condiciones de uso del modelo base Qwen3.8-27B deben consultarse por separado antes de uso comercial.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Looped-Qwen3.8-27B-Adapter-NInfer-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original (sliderforthewin): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentacion tecnica (matematicas, opciones y mediciones): https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md
- Paper LoopCD: https://arxiv.org/abs/2610.02185
- Artefacto base oficial en NInfer: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Variante GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Variante Ternary Bonsai 2.5 27B PTQ1_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Variante Ternary Bonsai 2.5 27B PQ2_0: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Variante Ternary Bonsai 2 27B: https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
