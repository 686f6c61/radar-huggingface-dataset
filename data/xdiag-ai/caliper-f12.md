# xdiag-ai/caliper-f12

## Resumen

Caliper F12 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por xdiag-ai, especializado en biometría fetal y preinforme obstétrico a partir de la pantalla de una ecografía. El modelo recibe como entrada una imagen de pantalla de ecografía obstétrica junto con una pregunta en portugués brasileño, y devuelve mediciones en texto corto (mm, cm/s o bpm) de estructuras como BPD, OFD, AC y FL, además de índices Doppler (arteria umbilical, ACM, arterias uterinas, ducto venoso), frecuencia cardiaca fetal y líquido amniótico.

La relevancia del modelo radica en su enfoque contra atajos: para la tarea de medición, la caja con el número impreso por la máquina se cubre, de modo que el modelo debe medir a partir de las cruces (calipers), la regla y la etiqueta corta visibles en la imagen. El adaptador tiene un tamaño de repositorio de 0,3 GB, se distribuye bajo licencia Apache 2.0 y está orientado a investigación, no a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32) sobre Qwen/Qwen3.5-4B (transformer multimodal con vision) |
| Parametros totales | No disponible (el adaptador se distribuye como pesos LoRA; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Portugues (brasileno) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Caliper F12 es un adaptador LoRA de rank 32 entrenado sobre Qwen/Qwen3.5-4B, un modelo base multimodal con capacidad de vision. El entrenamiento de esta version continua desde la epoca 2 y utiliza 6.226 pantallas de ecografia en 14.247 ejemplos: 10.247 de Doppler, frecuencia cardiaca fetal y liquido, mas 4.000 de biometria para evitar olvido catastrófico. Se uso una tasa de aprendizaje de 5e-5, una pasada (una epoca) y 11,2 horas de entrenamiento en una RTX 3080 Ti a 180 W.

Los datos provienen de un acervo clinico legado de ecografia obstetrica, con la verdad de referencia tomada del informe firmado, y la particion se realizo por paciente (10% de test, semilla fija). Como medida anti-atajo, en la tarea de medicion se cubre la caja con el numero impreso por la maquina, de forma que el modelo solo ve las cruces de medicion, la regla y la etiqueta corta.

## Capacidades

- Lectura de pantallas de ecografia obstetrica y extraccion de biometria fetal: BPD, OFD, AC, FL.
- Extraccion de indices Doppler: arteria umbilical, ACM, arterias uterinas y ducto venoso.
- Lectura de frecuencia cardiaca fetal (FHR) y liquido amniotico.
- Medicion desde las cruces (calipers) cuando el numero impreso esta cubierto.
- Generacion de preinforme obstetrico en texto corto con unidades (mm, cm/s, bpm).
- Procesamiento de imagen y texto (vision-lenguaje) con prompts y respuestas en portugues brasileno.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Extraccion estructurada de biometria fetal: a partir de una captura de pantalla de ecografia, el modelo devuelve BPD, OFD, AC y FL en milimetros, lo que permite poblar bases de datos clinicas o sistemas de historia electronica sin transcripcion manual.
- Preinforme obstetrico automatizado: el modelo genera un borrador de informe con las mediciones y los indices Doppler, que el medico revisa y firma, reduciendo el tiempo de documentacion.
- Control de calidad retrospectivo: procesar un acervo legado de pantallas para detectar discrepancias entre las mediciones registradas y las visibles en la imagen.
- Investigacion en ecografia obstetrica: usar el adaptador para anotar grandes volumenes de imagenes con mediciones cuantitativas y estudiar correlaciones con resultados perinatales.
- Asistencia en tiempo real durante el examen: integrado en una estacion de trabajo, el modelo puede mostrar las mediciones detectadas en pantalla para que el operador las confirme.
- Formacion y simulacion: comparar las mediciones del modelo con las de residentes en casos de prueba para evaluar la precision de la lectura de calipers.
- Validacion de algoritmos de medicion: servir como referencia o linea base en estudios comparativos frente a otros sistemas de biometria automatica.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Error medio BPD (medido) | 2,24 mm | Epoca 1 |
| Error medio AC (medido) | 8,02 mm | Epoca 1 |
| Error medio femur (medido) | 2,21 mm | Epoca 1 |
| Error medio CA (medido) | 5,72 mm | Epoca 2 |
| Error medio DOF (medido) | 2,35 mm | Epoca 2 |
| Edad gestacional correcta | 84% | Epoca 2, test de 414 examenes |
| Error medio CA (medido) | 6,97 mm | F12 (esta version) |
| Error medio ILA (liquido) | 0,76 cm | F12 (esta version) |

La model card indica que esta version lee Doppler, frecuencia cardiaca y liquido amniotico casi sin error, pero la medicion de CA empeoro respecto a la epoca 2. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; la inferencia requiere cargar el modelo base Qwen/Qwen3.5-4B.
- VRAM estimada: no disponible de forma explicita; para un modelo de 4B en precision completa se requiere aproximadamente 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una RTX 3080 Ti (12 GB) a 180 W.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3080 Ti o superiores, aunque no se documenta oficialmente.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT sobre Qwen, seria compatible con frameworks que soporten PEFT y modelos multimodales, pero no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliper F12 | Adaptador LoRA sobre 4B | No disponible | Biometria fetal en ecografia | Apache 2.0 | Hugging Face |
| Caliper F12b (version en uso) | Adaptador LoRA sobre 4B | No disponible | Biometria fetal en ecografia | No disponible | No publicada (solo se menciona) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables en la misma categoria (biometria fetal automatica desde pantalla de ecografia).

## Limitaciones y advertencias

- La medicion de CA empeoro respecto a la epoca 2 (6,97 mm de error medio).
- La medicion de liquido amniotico no tiene precision de informe clinico (ILA con 0,76 cm de error medio).
- No hay revision caso por caso por un medico.
- Es un modelo de investigacion: no sustituye el examen ni el informe del medico.
- Solo se publica el adaptador y la model card; no se publican pantallas de ecografia, informes ni datos de pacientes.
- El modelo esta entrenado y evaluado exclusivamente en portugues brasileno; no se documenta soporte de otros idiomas.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, aunque al ser un modelo de investigacion sin validacion clinica deben asumirse.
- La licencia Apache 2.0 permite uso comercial, pero el uso clinico no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/xdiag-ai/caliper-f12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
