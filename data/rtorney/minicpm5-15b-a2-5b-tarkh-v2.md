# RTorney/MiniCPM5-15B-A2.5B-Tarkh-v2

## Resumen

MiniCPM5-15B-A2.5B-Tarkh-v2 es una cuantización extrema del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo mezcla de expertos (MoE) con 15 mil millones de parámetros totales y 2,5 mil millones activos por token. Lo desarrolla RTorney (RubenTorney) mediante su motor y formato propietario Tarkh v2.0, orientado a ejecutar modelos de gran tamaño en dispositivos con memoria unificada limitada: teléfonos de 8-12 GB de RAM, iPhone y Raspberry Pi 5 de 8-16 GB, sin GPU discreta ni conexión a la nube.

El problema que resuelve es el de la huella de memoria: el checkpoint completo en BF16 ocupa 27,97 GiB y un Q4_K_M convencional 8,49 GiB, mientras que este bundle comprime los pesos a 4,04 GiB (2,31 bits por peso) manteniendo los 160 expertos sin podar y el enrutamiento top-16 exacto. La cuantización combina el esquema TVQ (trellis vector quantization) con PV-Tuning y asigna precisión distinta por rol de tensor: 2 bits para la mayoría de expertos, 2,5 bits para capas sensibles, 3 bits para atención y experto compartido, 4 bits para el lm_head e INT8 para los embeddings, dejando routers y RMSNorms en BF16/FP32 exactos.

La relevancia actual está en que demuestra que un MoE de 15B puede caber íntegramente en RAM de un móvil con cero fallos de página durante la decodificación, apoyándose en un borrador especulativo EAGLE-3 de 28,8 MiB para acelerar la generación. El precio es una degradación medible frente a BF16 (perplejidad +7,35 %, acuerdo top-1 del 83,74 %) y una caída notable en tareas generativas como HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 160 expertos y enrutamiento top-16; basado en openbmb/MiniCPM5-15B-A2.5B |
| Parametros totales | 15B (15 mil millones) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato Tarkh v2 (TVQ): TVQ2 (2 bits), TVQ2.5 (2,5 bits), TVQ3 (3 bits), TVQ4 (4 bits) e INT8 para embeddings; routers y RMSNorms en BF16/FP32. Equivale a 2,31 bits por peso |
| Idiomas soportados | no disponible (la model card menciona evaluación multilingüe de tool calling, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tarkh` (TARKH001, contenedor propio con pesos, tokenizador y config) y `.pack` para el borrador EAGLE-3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 160 expertos y enrutamiento top-16, del que se conservan intactos todos los expertos (0 % podados). Sobre ese checkpoint, el autor aplica una cuantización por rol de tensor con el formato Tarkh v2: los expertos MoE principales (67,1 % de los parámetros, 10,07B) se comprimen a TVQ2 con PV-Tuning; los expertos de capas de alta sensibilidad (23,5 %, 3,52B) a TVQ2.5; atención, experto compartido y capa densa de entrada (5,8 %, 869M) a TVQ3; el lm_head (1,8 %, 267M) a TVQ4 para logits de vocabulario completo; y los embeddings (1,8 %, 267M) a INT8 por fila. Routers y RMSNorms se mantienen en BF16/FP32 sin pérdida.

La innovación técnica principal es la compresión TVQ (trellis vector quantization) calibrada de extremo a extremo, que permite alcanzar 2,31 bits por peso manteniendo el enrutamiento exacto. El bundle incluye además un borrador especulativo EAGLE-3 alineado con el objetivo (`minicpm5-15b-eagle3-tarkh-v2.pack`, 28,8 MiB) con verificación sin descartes, que acelera la decodificación mediante árboles especulativos. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, con calidad degradada respecto al modelo en BF16 (perplejidad 3,435 frente a 3,200).
- Tool calling y function calling: la evaluación reporta 12/16 tareas superadas, 92,3 % de JSON válido, 92,3 % de nombres de herramienta correctos y 69,2 % de argumentos exactos.
- Abstención fiable: 100 % en las pruebas de abstención del conjunto de 16 tareas.
- Capacidades multilingües parciales: la evaluación de tool calling es multilingüe, aunque no se listan los idiomas soportados.
- Decodificación especulativa con borrador EAGLE-3 integrado para reducir latencia.
- Ejecución en CPU sobre ARM64 (Android, iOS, Raspberry Pi) y en arquitecturas de escritorio, con pesos totalmente residentes en RAM.
- Capacidad de código y matemáticas reducida: HumanEval 53,05 % y GSM8K 68,00 % en esta cuantización, frente a 76,83 % y 83,00 % en BF16.

## Casos de uso

- Asistentes locales en smartphone: el bundle de 4,04 GiB cabe completo en RAM en dispositivos de 8-12 GB, de modo que un asistente conversacional puede funcionar sin conexión y sin GPU discreta, con cero fallos de página durante la decodificación.
- Automatización de herramientas en el dispositivo: con 92,3 % de JSON válido y 100 % de abstención, es adecuado para orquestar llamadas a funciones locales (calendario, ficheros, APIs internas) en apps móviles donde no se quiere enviar datos a la nube.
- Despliegue en Raspberry Pi 5: en configuraciones de 8-16 GB permite montar un servicio de generación de texto de bajo consumo para domótica, registro de notas o respuestas a consultas sobre documentación local.
- Prototipado y evaluación de cuantizaciones: al incluir protocolo de evaluación reproducible, métricas de divergencia KL y comparativas con GGUF de referencia, sirve como banco de pruebas para estudiar el impacto de la compresión extrema en MoE.
- Investigación sobre decodificación especulativa: el borrador EAGLE-3 empaquetado y la verificación sin descartes permiten experimentar con aceleración de inferencia en entornos de memoria restringida.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en local, encaja en escenarios donde el texto no puede salir del dispositivo, como notas clínicas o documentos personales, aceptando la pérdida de calidad respecto a BF16.
- Filtrado y clasificación de texto en el borde: tareas de etiquetado, resumen corto o extracción de entidades donde el acuerdo top-1 del 83,74 % con BF16 es suficiente y prima el coste de memoria.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (evaluación `eval_tarkh`, 15.210 tokens):

| Metrica | Tarkh v2.0 (4,04 GiB) |
|---|---:|
| Divergencia KL forward vs BF16 | 0,2300 |
| Acuerdo top-1 exacto | 83,74 % |
| Acuerdo top-5 | 97,63 % |
| Tasa de volteo en alta confianza | 2,09 % |
| Perplejidad 6 dominios (BF16 → Tarkh v2) | 3,200 → 3,435 (+7,35 %) |

Calidad multibenchmark frente a BF16 y GGUF de la comunidad:

| Variante | Tamano | MMLU | ARC-C | HellaSwag | WinoGrande | Media 4 | GSM8K | HumanEval | PPL WT2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 27,97 GiB | 77,46 % | 51,71 % | 76,80 % | 69,22 % | 68,80 % | 83,00 % | 76,83 % | 9,664 |
| Q4_K_M oficial | 8,49 GiB | 78,33 % | 52,47 % | 76,60 % | 68,67 % | 69,02 % | 81,50 % | 75,00 % | 9,668 |
| IQ2_M de Bartowski | 5,41 GiB | 75,09 % | 48,21 % | 73,20 % | 67,09 % | 65,90 % | 73,50 % | 71,95 % | 10,859 |
| Tarkh v2.0 | 4,04 GiB | 69,21 % | 47,53 % | 71,50 % | 66,38 % | 63,66 % | 68,00 % | 53,05 % | 12,871 |

Tool calling multilingüe (16 tareas, temperatura 0,0):

| Variante | Tamano | Tasa de exito | JSON valido | Nombre herramienta | Argumentos exactos | Abstencion |
|---|---:|---:|---:|---:|---:|---:|
| Tarkh v2.0 | 4,04 GiB | 12/16 (75,0 %) | 92,3 % | 92,3 % | 69,2 % | 100,0 % |
| Q4_K_M oficial | 8,49 GiB | 14/16 (87,5 %) | 100,0 % | 100,0 % | 84,6 % | 100,0 % |
| Q2_K comunidad | 5,60 GiB | 14/16 (87,5 %) | 100,0 % | 100,0 % | 84,6 % | 100,0 % |
| IQ2_M de Bartowski | 5,41 GiB | 12/16 (75,0 %) | 84,6 % | 84,6 % | 69,2 % | 100,0 % |

## Requisitos de hardware

- VRAM/RAM estimada: 4,04 GiB para los pesos más el overhead del runtime; el autor indica que cabe residente al 100 % en RAM en dispositivos de 8-12 GB.
- Dispositivos objetivo: smartphones Android e iPhone de 8-12 GB, Raspberry Pi 5 de 8-16 GB, y equipos de escritorio sin GPU discreta.
- GPU: no se documenta soporte ni rendimiento en GPU (A100, H100, RTX 4090); el diseño está orientado a CPU ARM64.
- Cabe en GPU de consumo por tamaño, pero el motor Tarkh v2 no declara backend CUDA en la información disponible.
- Opciones de despliegue: motor Tarkh v2.0 (C++20, `quanta_core`) del repositorio RubenTorney/tarkh; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que la decodificación especulativa EAGLE-3 reduce el coste y que no hay fallos de página en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media 4 bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B Tarkh v2.0 | 15B totales, 2,5B activos | no disponible | 63,66 % | Apache 2.0 | Hugging Face, formato `.tarkh` |
| MiniCPM5-15B-A2.5B Q4_K_M oficial | 15B totales, 2,5B activos | no disponible | 69,02 % | Apache 2.0 | GGUF, 8,49 GiB |
| MiniCPM5-15B-A2.5B IQ2_M (Bartowski) | 15B totales, 2,5B activos | no disponible | 65,90 % | Apache 2.0 | GGUF, 5,41 GiB |
| MiniCPM5-15B-A2.5B BF16 | 15B totales, 2,5B activos | no disponible | 68,80 % | Apache 2.0 | safetensors, 27,97 GiB |

## Limitaciones y advertencias

- Degradación medible frente a BF16: perplejidad +7,35 %, acuerdo top-1 del 83,74 % y caída fuerte en HumanEval (76,83 % → 53,05 %), lo que desaconseja su uso para generación de código en producción.
- El tool calling pierde precisión: 69,2 % de argumentos exactos frente al 84,6 % de Q4_K_M, con 92,3 % de JSON válido.
- El formato `.tarkh` es propietario y requiere el motor Tarkh v2.0; no hay evidencia de soporte en ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería es poco extendida: el soporte comunitario y la validación independiente son mínimos.
- Los benchmarks los publica el propio autor con su protocolo; no se han replicado de forma independiente en la información disponible.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni idiomas soportados oficialmente.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización a 2 bits en la mayoría de expertos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B y del motor Tarkh por separado.
- No se documenta la longitud de contexto soportada, un dato crítico para planificar despliegues con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RTorney/MiniCPM5-15B-A2.5B-Tarkh-v2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio del motor Tarkh: https://github.com/RubenTorney/tarkh
- Metodología de calidad v2: https://github.com/RubenTorney/tarkh/blob/main/docs/QUALITY-PAPER-v2.md
- Protocolo de evaluación: https://github.com/RubenTorney/tarkh/blob/main/benchmarks/QUALITY-PROTOCOL.md
