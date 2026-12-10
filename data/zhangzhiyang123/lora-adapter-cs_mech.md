# zhangzhiyang123/lora-adapter-CS_mech

## Resumen

El repositorio `zhangzhiyang123/lora-adapter-CS_mech` no es un modelo independiente, sino una coleccion de adaptadores LoRA (Low-Rank Adaptation) entrenados sobre el modelo base Qwen3-4B-Base. Lo desarrolla el autor zhangzhiyang123 como material reproducible para el manuscrito *A grouped-query attention key–value group selects between competing evidence in a language model*, centrado en interpretabilidad mecanistica. Su proposito no es el despliegue generalista, sino servir como artefacto experimental para estudiar como un modelo selecciona entre evidencias contradictorias durante el post-entrenamiento.

Cada adaptador se entrena con rango LoRA 32, alpha 64 y dropout 0.05 sobre las proyecciones q, k, v, o, gate, up y down del transformer Qwen3 de 4.000 millones de parametros, en formato chat y con 1.000 pasos (unas ocho epocas sobre 4.000 muestras). El repositorio organiza los checkpoints en brazos experimentales (A_general, B_true_repair, C_sham_repair, D_wrong_repair y series de dosis G25/G50/G75) con multiples semillas y pasos intermedios, lo que permite analisis de dosis-respuesta y de control de revision.

Su relevancia es metodologica: ofrece checkpoints intermedios y manifiestos con hashes SHA-256 que facilitan la replicacion de estudios de interpretabilidad sobre attention de grupo-consulta (GQA). No esta pensado como un asistente listo para produccion, sino como un conjunto de pesos de investigacion con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only Qwen3 (base Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.000 millones en el modelo base; adaptadores LoRA de rango 32 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (adaptadores); el modelo base Qwen3 se rige por Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json + training_manifest.json) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Base, un transformer decoder-only con atencion de grupo-consulta (GQA). Sobre el se aplican adaptadores LoRA de rango 32, alpha 64 y dropout 0.05 en las proyecciones q, k, v, o, gate, up y down. El entrenamiento usa AdamW con learning rate 1e-4, schedule coseno, tamano de batch efectivo 32, 1.000 pasos (aproximadamente ocho epocas sobre 4.000 muestras) y precision bfloat16, mediante el script `posttraining/train/train_lora.py`.

Los brazos experimentales comparten, dentro de cada semilla, la misma mitad general de datos, los mismos prompts de usuario en la mitad de correccion, la misma inicializacion LoRA y el mismo orden de datos. El brazo A usa solo datos generales de instruccion; B anade ejemplos que identifican una afirmacion corrompida y la reparan correctamente; C usa los mismos prompts pero con objetivos que senalan otra afirmacion correcta y la sustituyen por un atributo erroneo (sham repair); D senala la misma afirmacion erronea que B pero aporta una reparacion incorrecta. Las series G25/G50/G75 mezclan el 25, 50 y 75 por ciento de reparaciones verdaderas con reparaciones sham. Los datos se regeneran con `posttraining/data/make_sft_arms.py --seed N` y `analysis/rev1/make_arm_d.py --seed N`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B-Base en modo no-thinking (la evaluacion usa la plantilla chat en modo no-thinking).
- Reparacion controlada de afirmaciones: los adaptadores del brazo B aprenden a identificar una afirmacion corrompida y sustituirla por la version correcta.
- Discriminacion de evidencia contradictoria: los brazos C y D permiten estudiar como el modelo elige entre evidencias en conflicto.
- Analisis de dosis-respuesta: las series G25/G50/G75 permiten medir el efecto de la proporcion de reparaciones verdaderas frente a sham.
- Checkpoints intermedios (pasos 10, 20, 50, 100, 200, 500, 1000) para estudiar la dinamica del entrenamiento.
- Multiples semillas (1-3 en original y dosis, 1-6 en revision) para analisis de robustez estadistica.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: cargar los checkpoints con `PeftModel.from_pretrained` y ejecutar los scripts `analysis/p0/p0_3_rescan.py` o `analysis/rev1/rev1_rescan.py` para reproducir los analisis del manuscrito sobre seleccion de evidencia.
- Estudio de GQA y atencion: comparar brazos B, C y D para aislar que cabezas o grupos key-value intervienen en la seleccion entre evidencias contradictorias.
- Analisis de dosis-respuesta: usar G25/G50/G75 para medir como varia el comportamiento del modelo al incrementar la proporcion de reparaciones verdaderas en los datos de entrenamiento.
- Control de revision experimental: el brazo D (reparacion incorrecta) sirve como control negativo para verificar que el efecto observado no se debe solo al formato de la tarea.
- Replicacion de experimentos de post-entrenamiento: los manifiestos con hashes SHA-256 de pesos y datos permiten verificar la integridad de cada checkpoint antes de reutilizarlo.
- Docencia y formacion: usar los adaptadores como ejemplo practico de entrenamiento LoRA controlado con brazos apareados y semillas multiples.
- Base para experimentos propios: partir del brazo B o de los checkpoints intermedios como inicializacion para nuevos estudios de correccion de afirmaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B-Base en bfloat16 requiere aproximadamente 8 GB de VRAM para los pesos; con cuantizacion de 8 bits baja a unos 4-5 GB y con 4 bits a unos 2,5-3 GB. Los adaptadores LoRA anaden una cantidad marginal de memoria.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX A6000 son suficientes para inferencia en bfloat16.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas de VRAM en cuantizacion de 4 u 8 bits, y en 12-16 GB en bfloat16.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card con `merge_and_unload`); vLLM, llama.cpp, Ollama y TGI no estan documentados para estos adaptadores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lora-adapter-CS_mech | 4.000 M (base) + LoRA r=32 | no disponible | Adaptador LoRA de investigacion | MIT (base Apache-2.0) | Hugging Face, 0 descargas |
| Qwen3-4B-Base | 4.000 M | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA genericos sobre Qwen3 | 4.000 M (base) + LoRA | no disponible | Ajuste de instrucciones | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generalista: los adaptadores estan entrenados para tareas experimentales de reparacion de afirmaciones y su uso fuera de ese contexto puede degradar el comportamiento del modelo base.
- Riesgo de alucinacion: al estar entrenados sobre datos sinteticos de correccion, pueden generar reparaciones plausibles pero incorrectas, especialmente el brazo D (reparacion incorrecta) y los brazos sham.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; los datos de entrenamiento son sinteticos y controlados, lo que limita la cobertura de dominios reales.
- Idiomas: no se especifican idiomas soportados; se desconoce si los adaptadores conservan el multilingueismo del modelo base.
- Contexto: la longitud de contexto no se documenta para los adaptadores; se hereda del modelo base pero no se verifica.
- Licencia: los adaptadores son MIT, pero el modelo base Qwen3-4B-Base esta sujeto a Apache-2.0; el uso comercial combinado debe cumplir ambas licencias.
- Reproducibilidad: requiere el codigo del repositorio GitHub y los scripts de generacion de datos para reconstruir los brazos; los checkpoints intermedios son numerosos y el repositorio tiene 0 descargas, por lo que no hay validacion externa.
- No apto para produccion sin evaluacion previa: no hay benchmarks publicados ni pruebas de robustez fuera del manuscrito.

## Enlaces

- Hugging Face: https://huggingface.co/zhangzhiyang123/lora-adapter-CS_mech
- Codigo del proyecto: https://github.com/zzy123222/CS_mech
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
