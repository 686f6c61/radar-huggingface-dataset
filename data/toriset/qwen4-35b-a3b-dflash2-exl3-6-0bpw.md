# toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un *drafter* (modelo borrador) para decodificación especulativa de tipo block, cuantizado en formato EXL3 a 6.0 bits por peso. Lo publica el usuario toriset como componente auxiliar del modelo objetivo Qwen4-35B-A3B en su versión EXL3 2.0 bpw (v2), y deriva del checkpoint BF16 RadixArk/Qwen4-35B-A3B-Dflash2. Su función es proponer bloques de tokens que el modelo grande verifica en paralelo, acelerando la decodificación sin alterar las respuestas finales.

El drafter combina cinco capas GQA con ventana deslizante, un esquema de bloque de tamaño 8 (un token ancla más 7 propuestas) y un selector top-16 de rango 256 cuyos codebooks permanecen en FP16. Toma las activaciones de las capas `[19, 23, 27, 31, 35]` del modelo objetivo. El repositorio ocupa 0.5 GB y el checkpoint pesa 456.6 MB, con 267.9M parámetros lineales cuantizados y 127.1M parámetros del selector en FP16.

La relevancia de esta pieza es práctica: frente a la cabeza MTP-2 integrada en el propio checkpoint, mejora un 57% los tokens por paso en modo greedy y un 49% en muestreo, con un aumento de velocidad de decodificación del 42% y 29% respectivamente sobre una RTX 4080 SUPER. Está calibrado específicamente contra los pesos del objetivo v2, no contra la versión anterior, lo que condiciona su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa por bloques: 5 capas GQA con ventana deslizante, bloque de 8 (ancla + 7 propuestas), selector top-16 de rango 256, taps en capas [19, 23, 27, 31, 35] del objetivo |
| Parámetros totales | 228.266.752 (según safetensors); 267.9M lineales cuantizados + 127.1M del selector en FP16 según model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Depende del objetivo; el ejemplo de carga usa caché de 65536 y caché de drafter de 2048 |
| Tipos de cuantización | EXL3 6.0 bpw (LDLQ unilateral); codebooks del selector en FP16 |
| Idiomas soportados | No disponible (calibrado con prompts sin `ro` ni `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

El drafter es un modelo auxiliar de tamaño reducido que predice varios tokens futuros por paso para que el modelo objetivo los verifique en bloque. Su arquitectura consta de cinco capas de atención GQA con ventana deslizante que consumen las activaciones de cinco capas concretas del objetivo (19, 23, 27, 31 y 35). Genera bloques de 8 tokens (uno ancla y siete propuestas) y utiliza un selector top-16 de rango 256 para elegir candidatos. Los 127.1M parámetros del selector se mantienen en FP16 porque el cargador original los lee sin cuantizar.

La calibración es el punto técnico diferencial. A diferencia de la conversión upstream, que genera drafters sin calibrar, este build obtiene las matrices de Hessian enganchándose a cada capa `Linear` del drafter mientras este opera contra los taps del objetivo v2 a 2.0 bpw. Se usaron 200 prompts del split de calibración (excluyendo `ro` y `zh`), mitad greedy y mitad con `T=1.0, top_p=0.95, top_k=20`, totalizando 92.916 tokens a 3.34 tokens por paso, 47 tensores con al menos 146k filas cada uno, alimentados al conversor como LDLQ unilateral. El resultado es un drafter acoplado al objetivo concreto: 138 de sus 219 tensores difieren del build anterior calibrado sobre v1.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa por bloques sobre el objetivo Qwen4-35B-A3B EXL3 2.0 bpw v2.
- Predicción de bloques de 8 tokens (ancla más 7 propuestas) con verificación por el modelo objetivo.
- Selección de candidatos mediante selector top-16 de rango 256.
- Aceleración de decodificación en modo greedy y en muestreo (`T=1.0, top_p=0.95, top_k=20`).
- Integración con el servidor `exl3_api_server.py` del repositorio y con la API `exl3x.serve`.
- Carga como block drafter en ExLlamaV3 1.7.0 estándar, con la salvedad del tap de media de streams.
- No realiza generación autónoma de texto, razonamiento, código ni matemáticas por sí mismo: su salida siempre es verificada por el objetivo.

## Casos de uso

- Aceleración de inferencia en producción sobre Qwen4-35B-A3B EXL3 2.0 bpw v2: desplegando este drafter junto al objetivo con `--dflash2`, se obtiene un aumento medido del 42% en velocidad de decodificación greedy y del 29% en muestreo respecto a la cabeza MTP-2 integrada, sin cambiar las respuestas.
- Servicio de chat interactivo de baja latencia: el incremento de tokens por paso (3.45 greedy, 3.13 muestreado) reduce el tiempo hasta el primer token completo de una respuesta en despliegues con RTX 4080 SUPER o GPUs de gama similar.
- Evaluación de código ejecutado: en la suite de 27 tareas el rendimiento se mantiene en 23/27 con 192.8 tok/s agregados frente a 161.2 con MTP-2, lo que lo hace adecuado para pipelines de generación y verificación de código donde el throughput importa.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 456.6 MB, cabe holgadamente junto al objetivo cuantizado a 2.0 bpw en una RTX 4080 SUPER, permitiendo decodificación especulativa fuera de clústeres de datacenter.
- Investigación sobre decodificación especulativa: sirve como caso de estudio de calibración acoplada al objetivo (LDLQ unilateral sobre taps reales) y de sensibilidad del acceptance rate a la distribución del modelo verificado.
- Integración en servidores compatibles con ExLlamaV3: mediante `exl3x.serve.load` o `Generator(..., draft_model=...)` se incorpora a stacks existentes de generación de texto con caché de 65536 tokens y caché de drafter de 2048.

## Benchmarks y rendimiento

Resultados sobre el objetivo v2, 48 prompts del split de evaluación, 384 tokens nuevos cada uno (~17.7k tokens por brazo), `effort=low`, RTX 4080 SUPER, caché K/V EXL3 de 4 bits en el objetivo y verificación por bloques:

| Drafter | Greedy tok/step | Greedy tok/s | Muestreado tok/step | Muestreado tok/s |
|---|---:|---:|---:|---:|
| Este (6.0 bpw, calibrado en v2) | 3.45 | 229 | 3.13 | 197 |
| 6.0 bpw calibrado en v1 (build anterior) | 3.50 | 232 | 3.07 | 197 |
| Drafter BF16 | 3.48 | 212 | 3.04 | 177 |
| MTP-2 (cabeza propia del checkpoint) | 2.20 | 161 | 2.10 | 153 |

Frente a MTP-2: +57% greedy y +49% muestreado en tokens por paso; +42% y +29% en velocidad de decodificación. La recalibración de v1 a v2 es neutra en este conjunto (+2.2% muestreado, −1.7% greedy), dentro de la banda de ruido. En la suite de 27 tareas de código ejecutado se mantiene 23/27 con 192.8 tok/s agregados (161.2 con MTP-2). El autor indica tratar ±2% en tok/step como ruido entre hosts y estados de GPU.

## Requisitos de hardware

- VRAM estimada: 456.6 MB para el drafter, más la VRAM del objetivo Qwen4-35B-A3B EXL3 2.0 bpw (no especificada en la información disponible).
- GPU recomendada por el autor: RTX 4080 SUPER (mediciones realizadas en ella); el servidor de referencia de 1M tiered se usó para la suite de código.
- Cabe en GPU de consumo: sí, el drafter por sí solo ocupa menos de 0.5 GB; el requisito real lo marca el objetivo.
- Opciones de despliegue: ExLlamaV3 1.7.0 como block drafter, el servidor `exl3_api_server.py` del repositorio con `--preset qwen4` y `--dflash2`, y la API en proceso `exl3x.serve.load`.
- Latencia y throughput: 229 tok/s greedy y 197 tok/s muestreado en RTX 4080 SUPER; 192.8 tok/s agregados en la suite de 27 tareas de código.
- Nota de despliegue: ExLlamaV3 1.7.0 estándar exporta la media de streams en lugar del tap correcto y pierde ~22% de acceptance (2.66 frente a 3.41 tok/step en 8 prompts); es necesario aplicar la corrección de taps del repositorio.

## Comparativa con modelos similares

| Drafter | Formato | Tokens por paso (greedy / muestreado) | Velocidad (greedy / muestreado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (EXL3 6.0 bpw, v2) | EXL3, 456.6 MB | 3.45 / 3.13 | 229 / 197 tok/s | Apache 2.0 | Hugging Face |
| EXL3 6.0 bpw calibrado en v1 | EXL3 | 3.50 / 3.07 | 232 / 197 tok/s | Apache 2.0 | Hugging Face |
| DFlash2 BF16 | BF16 | 3.48 / 3.04 | 212 / 177 tok/s | Apache 2.0 (según repo base) | Hugging Face |
| MTP-2 (cabeza del checkpoint) | Integrada en el objetivo | 2.20 / 2.10 | 161 / 153 tok/s | Apache 2.0 | Incluida en el checkpoint |

## Limitaciones y advertencias

- Acoplamiento estricto al objetivo: el drafter está calibrado contra Qwen4-35B-A3B EXL3 2.0 bpw v2; 138 de sus 219 tensores difieren del build calibrado en v1 y el acceptance depende de la distribución de tokens del objetivo.
- No es un modelo autónomo: no genera respuestas por sí mismo; su salida siempre pasa por la verificación del objetivo, de modo que solo afecta a la velocidad, nunca a las respuestas.
- Requiere corrección de taps: con ExLlamaV3 1.7.0 estándar se pierde ~22% de acceptance por exportar la media de streams en lugar del tap correcto.
- Idiomas no declarados y calibración sin prompts en `ro` ni `zh`, lo que puede reducir el acceptance en esos idiomas.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: ecosistema muy reciente, con poca validación externa independiente.
- Ruido de medición: el autor advierte de ±2% en tok/step entre hosts y estados de GPU; las cifras provienen de una única RTX 4080 SUPER.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible para este componente; hereda los del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del objetivo y del checkpoint base por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-DFlash2-EXL3-6.0bpw
- Modelo base (BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo v2: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw-v2
- Runtime ExLlamaV3: https://github.com/turboderp-org/exllamav3
