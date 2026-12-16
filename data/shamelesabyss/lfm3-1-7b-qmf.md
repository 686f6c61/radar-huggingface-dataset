# ShamelesAbyss/LFM3-1.7B-QMF

## Resumen

LFM3-1.7B-QMF es un paquete de artefactos cuantizados en formato nativo Quantum Morph Format (QMF v1), derivado del modelo LiquidAI/LFM3-1.7B de Liquid AI. Lo publica el usuario ShamelesAbyss bajo el paraguas de Quantum Morph Laboratory (PROJECT CHIMERA, version 0.9.0). No es un modelo afinado ni un checkpoint estandar de Transformers o GGUF: es una transformacion del checkpoint base (commit f382538cba9c99c6706a608e91c567c7b530b751) a un formato propietario que requiere el runtime pure-Rust de QML para su carga e inferencia.

El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models, de arquitectura hibrida (combinacion de capas lineales/SSM y atencion) orientada a razonamiento con trazas think. El bundle QMF incluye variantes comprimidas con politicas QMR-275 (2.750 bpp) y QMR-250 (2.500 bpp), ademas de un baseline INT3 con Hadamard (3.259 bpp), con mediciones de perplexidad, acuerdo top-1 y coseno final frente al baseline BF16.

Su relevancia es limitada pero especifica: documenta de forma empirica el limite practico de compresion de un modelo hibrido de 1.7B con modo razonamiento, mostrando que por debajo de 2.75 bpp las cadenas think entran en bucles de repeticion. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (liquid/hybrid, modelo base LFM3 de Liquid AI); formato nativo QMF v1 |
| Parametros totales | 1.7B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3 con Hadamard (3.259 bpp), QMR-275 (2.750 bpp), QMR-250 (2.500 bpp); baseline BF16 de referencia (16.004 bpp) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0, con umbral de ingresos anuales de 10M USD para uso comercial) |
| Formato de pesos | QMF v1 (Quantum Morph Format, nativo de quantum-morph-laboratory); no es GGUF ni safetensors cargable en Transformers |
| Tamano del repo | 1.9 GB |
| Libreria | quantum-morph-laboratory |
| Revision del modelo base | f382538cba9c99c6706a608e91c567c7b530b751 |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea la arquitectura Liquid Foundation Model, de tipo hibrido: combina operadores lineales/SSM con capas de atencion, lo que reduce el coste de inferencia en contextos largos frente a un transformer denso convencional. El bundle QMF no modifica los pesos en sentido de entrenamiento; aplica cuantizacion post-entrenamiento con politicas propietarias QMR (QMR-275, QMR-250) y un baseline INT3 con transformada de Hadamard y calibracion con token BOS.

Las mediciones del autor se realizaron en un runtime pure-Rust de QML con backend WGPU Hybrid sobre una NVIDIA GeForce RTX 4070 Laptop GPU, con kv_cache_mode=int8, 154/154 operaciones lineales/embedding residentes en GPU y 0 operaciones lineales en CPU. La validacion de respuestas finales elimina las trazas think antes de evaluar. El autor documenta que QMR-225 (2.250 bpp) y QMR-200-v2 (2.000 bpp) fueron evaluados pero retenidos de la distribucion por degradacion severa (ratios de perplexidad de 6.097x y 12.535x, 0/12 en titan-suite-v1 y 8 y 12 bucles de repeticion respectivamente).

## Capacidades

- Generacion de texto conversacional y modo razonamiento con trazas think (heredadas del modelo base LFM3).
- Razonamiento multi-paso mediante cadenas think, aunque con riesgo de bucles de repeticion en las variantes mas comprimidas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- Ejecucion nativa exclusivamente a traves del runtime QML pure-Rust (WGPU Hybrid); no hay soporte documentado para llama.cpp, vLLM, Ollama ni TGI.

## Casos de uso

- Investigacion sobre limites de cuantizacion en modelos hibridos con razonamiento: el bundle permite reproducir las curvas de perplexidad, acuerdo top-1 y coseno final frente al baseline BF16 para caracterizar donde se rompen las cadenas think.
- Estudio de formatos de pesos alternativos: util para quienes evaluan formatos nativos propietarios (QMF) frente a GGUF o safetensors en terminos de tamano efectivo, VRAM y fidelidad numerica.
- Pruebas de runtime QML: sirve como caso de prueba para validar la implementacion WGPU Hybrid, el modo kv_cache int8 y la gestion de operaciones GPU-resident.
- Experimentos de compresion extrema en modelos de 1.7B: referencia documentada de que 2.75 bpp es el limite practico antes de la degradacion en modelos densos/hibridos con razonamiento.
- Analisis de robustez frente a repeticion: las variantes QMR-275 y QMR-250 permiten medir la tasa de bucles de repeticion en cadenas think bajo distintas politicas de compresion.
- Reproduccion de benchmarks internos (titan-suite-v1): permite verificar las cifras publicadas (9/12 en BF16, 5/12 en INT3, 3/12 en QMR-275, 2/12 en QMR-250) en hardware equivalente.

## Benchmarks y rendimiento

Resultados medidos por el autor en QML pure-Rust (WGPU Hybrid, RTX 4070 Laptop GPU, kv_cache int8, BOS habilitado, trazas think eliminadas para la validacion):

| Artefacto | Metodo | Tamano completo | bpp efectivo | VRAM de pesos | titan-suite-v1 | Ratio de perplexidad | Acuerdo top-1 | Coseno final |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia (BF16) | Baseline sin comprimir | 3,458,425,926 B | 16.004 bpp | 3296.69 MiB | 9/12 (75.0%) | 1.000x (11.39) | 100.0% | 1.000 |
| int3_hadamard.qmf | INT3 con Hadamard (BOS-cal) | 704,368,568 B | 3.259 bpp | 670.19 MiB | 5/12 (41.7%) | 1.293x | 77.2% | 0.916 |
| qmr-275.qmf | QMR-275 (protegido, hibrido Liquid) | 594,266,330 B | 2.750 bpp | 565.19 MiB | 3/12 (25.0%) | 1.978x | 61.4% | 0.835 |
| qmr-250.qmf | QMR-250 (protegido, hibrido Liquid) | 540,240,386 B | 2.500 bpp | 513.66 MiB | 2/12 (16.7%) | 3.231x | 53.2% | 0.744 |

Variantes evaluadas y no distribuidas: QMR-225 (2.250 bpp, ratio 6.097x, 0/12, 8 bucles de repeticion) y QMR-200-v2 (2.000 bpp, ratio 12.535x, 0/12, 12 bucles de repeticion).

## Requisitos de hardware

- VRAM de pesos: 3296.69 MiB en BF16; 670.19 MiB en INT3 Hadamard; 565.19 MiB en QMR-275; 513.66 MiB en QMR-250 (medidos en el runtime QML).
- VRAM total estimada: hay que sumar la cache KV en int8 y buffers del runtime; no se publica cifra agregada.
- GPU recomendadas: el autor midio en NVIDIA GeForce RTX 4070 Laptop GPU con WGPU Hybrid; no hay datos para A100, H100 ni otras GPUs.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo con al menos ~1 GB de VRAM libre para pesos en las variantes QMR, mas overhead de cache KV y runtime.
- Opciones de despliegue: exclusivamente el runtime nativo QML pure-Rust (distribucion via GitHub Releases del repositorio); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamelesAbyss/LFM3-1.7B-QMF (QMR-275) | 1.7B | no disponible | 3/12 en titan-suite-v1; ratio de perplexidad 1.978x | lfm1.0 | HF, runtime QML |
| LiquidAI/LFM3-1.7B (BF16) | 1.7B | no disponible | 9/12 en titan-suite-v1 (referencia) | lfm1.0 | HF, Transformers |
| Qwen2.5-1.5B | 1.5B | 32K (segun especificacion del modelo) | no comparable directamente | Apache 2.0 | HF, Transformers, GGUF |
| Llama 3.2 1B | 1.2B | 128K (segun especificacion del modelo) | no comparable directamente | Llama 3.2 Community License | HF, Transformers, GGUF |

La comparativa con Qwen2.5-1.5B y Llama 3.2 1B es orientativa por tamano; no hay benchmarks comunes publicados en la informacion disponible para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No es un modelo afinado ni un checkpoint estandar: no se puede cargar con Transformers, llama.cpp, Ollama ni vLLM. Requiere el runtime nativo QML pure-Rust.
- Degradacion severa con la compresion: QMR-275 pierde mas de la mitad de aciertos en titan-suite-v1 respecto al BF16 (3/12 frente a 9/12) y multiplica la perplexidad por 1.978x; QMR-250 la multiplica por 3.231x con solo 2/12.
- Riesgo alto de bucles de repeticion en cadenas think: el autor documenta 8 y 12 bucles en QMR-225 y QMR-200-v2, y senala que el limite practico esta en 2.75 bpp.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; previsiblemente elevado en las variantes mas comprimidas por la perdida de fidelidad numerica.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: LFM Open License v1.0 con umbral de ingresos anuales de 10M USD para uso comercial; es obligatorio revisar LICENSE y ATTRIBUTION.md.
- El repositorio incluye una nota de aclaracion (GENESIS, 2026-12-10) que indica que no se reclaman nuevos resultados de calidad, throughput o compatibilidad tras la revision de metadatos; las mediciones historicas se conservan tal cual.
- El autor indica que las mediciones se hicieron en un entorno concreto (RTX 4070 Laptop, WGPU Hybrid, kv_cache int8); no hay garantia de reproducibilidad en otro hardware o configuracion.
- El modelo base es de Liquid AI y el bundle es una transformacion de terceros; la responsabilidad sobre la calidad del artefacto recae en el publicador ShamelesAbyss.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/LFM3-1.7B-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del publicador (GitHub Releases de QML): no disponible como URL directa en la informacion proporcionada; la model card remite a la seccion GitHub Releases del repositorio.
- Documentacion de recuperacion citada en la model card: RECOVERY_GENESIS.md (en el repositorio del modelo).
- Manifiesto de checksums: SHA256SUMS.txt (en el repositorio del modelo).
- Licencia y atribucion: LICENSE y ATTRIBUTION.md (en el repositorio del modelo).
