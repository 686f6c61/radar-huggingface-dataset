# Xylolabs/GLM-5.3-Flash-Strata-tt-model

## Resumen
GLM-5.3-Flash-Strata-tt-model es un paquete de despliegue comunitario publicado por Xylolabs que permite ejecutar el modelo `zai-org/GLM-5.3-Flash` sobre hardware Tenstorrent Blackhole (configuración `P300x2`, cuatro chips en anillo 1x4). No se trata de un modelo entrenado desde cero, sino de una adaptación de inferencia con pesos y scripts listos para el stack `tt-strata`, `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI.

El modelo base es un transformer de tipo MoE (según las etiquetas del repositorio), y el paquete aplica paralelismo tensor y de expertos en configuración TP4+EP4 sobre los cuatro chips. Su relevancia radica en demostrar inferencia de un modelo MoE de gran tamaño en aceleradores Blackhole con un flujo reproducible mediante `tt-model` (pull, serve, check, stop), con métricas medidas en una TT-QuietBox 2.

El contexto por defecto es de 4.224 tokens, el servicio es solo texto y de un único usuario (`max_num_seqs: 1`). El proyecto es experimental, independiente de Tenstorrent, y mantiene la licencia MIT de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del repo; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens (por defecto) |
| Tipos de cuantizacion | no disponible (pesos cargados desde el repo upstream; almacén EP4 Strata) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | Almacén local Strata EP4 (~295 GB en NVMe) construido desde los pesos de `zai-org/GLM-5.3-Flash` (commit `46a050bec130`) |

## Arquitectura y entrenamiento
El paquete no documenta el entrenamiento del modelo base; se limita a describir el despliegue. El modelo `zai-org/GLM-5.3-Flash` se etiqueta como MoE y se ejecuta con paralelismo tensor 4 y paralelismo de expertos 4 (TP4+EP4) repartido en cuatro chips Blackhole p300c conectados en `FABRIC_1D_RING`.

La pila de ejecución combina `tt-strata`, `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con decodificación trazada simple (MTP desactivado). El primer arranque construye un almacén de pesos EP4 local de aproximadamente 295 GB en NVMe a partir de los pesos upstream, salvo que se indique un directorio `--store` existente. La carga en frío de pesos en la GDDR6 de los cuatro chips tarda unos 109 s una vez empaquetado el almacén.

## Capacidades
- Generación de texto en modo chat/servidor HTTP compatible con OpenAI (`tt-model serve`).
- Inferencia MoE con paralelismo tensor y de expertos en cuatro chips Blackhole.
- Servicio de un único usuario concurrente (`max_num_seqs: 1`).
- Contexto de hasta 4.224 tokens por defecto.
- Verificación básica de funcionamiento mediante `tt-model check`.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso
- Evaluación de hardware Tenstorrent: validar el rendimiento de un MoE grande en una TT-QuietBox 2 con métricas reproducibles (TTFT, tokens/s, vatios por token).
- Prototipado de servicios compatibles con OpenAI: integrar el endpoint HTTP en clientes existentes que esperan la API de OpenAI sin cambiar el código de aplicación.
- Investigación en paralelismo de expertos: estudiar el comportamiento de TP4+EP4 y del almacén Strata en cuatro chips con anillo 1x4.
- Benchmarking energético: medir consumo por token (7,224 J/tok en el perfil publicado) para comparar eficiencia frente a GPU.
- Demostraciones internas de generación de texto con contexto moderado (4.224 tokens) en entornos de laboratorio.
- Pruebas de portabilidad de pesos: generar y reutilizar el almacén EP4 local (~295 GB) para arranques posteriores más rápidos (~109 s de carga en frío).

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2.325,0 | 220,23 | 27,18 | 196,4 | 7,224 | 4 chips TP4+EP4, d4096: 26,64 tok/s; 28,19 GiB/chip |

Medido en TT-QuietBox 2 (4 x Blackhole p300c, anillo 1x4, TDP 125 W por chip), batch 1, decodificación trazada simple (MTP desactivado), `ttnn` 0.83.0 y potencia sumada a 4 Hz con hwmon. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware obligatorio: 4 chips Blackhole p300c en anillo 1x4 (TT-QuietBox 2 o 2 x p300c), 128 GB totales de GDDR6.
- Memoria por chip: aproximadamente 28,19 GiB en el perfil d4096.
- Almacenamiento: unos 295 GB en NVMe para el almacén EP4 Strata.
- Software: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager`, `ttnn==0.83.0` y SFPI 7.96.0 (instalado por `install.sh` si es necesario).
- No cabe en GPU de consumo: el paquete está diseñado exclusivamente para Blackhole.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`; servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 2.325 ms con ISL 512, 220,23 tok/s de prefill y 27,18 tok/s de generación para un usuario.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparativas con otros modelos ni con despliegues equivalentes en GPU.

## Limitaciones y advertencias
- Requiere exactamente cuatro chips Blackhole en anillo 1x4; no es portable a otras configuraciones.
- El primer arranque necesita construir un almacén de ~295 GB en NVMe, lo que implica tiempo y espacio considerables.
- Solo texto, un único usuario (`max_num_seqs: 1`) y contexto por defecto de 4.224 tokens.
- Port comunitario experimental: la paridad capa por capa en CPU FP32 pasa, pero no se han ejecutado suites completas de tareas downstream.
- La carga en frío de pesos tarda unos 109 s.
- Riesgo de alucinación y sesgos del modelo base no evaluados en este paquete.
- Licencia MIT para los pesos y Apache-2.0 para scripts y servidor; verificar obligaciones de atribución en uso comercial.
- Proyecto independiente no afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.3-Flash-Strata-tt-model
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- tt-strata: https://github.com/XylolabsInc/tt-strata/tree/2caf4337c4d2f121c1d8e93a8ae31fbd074653e9
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
