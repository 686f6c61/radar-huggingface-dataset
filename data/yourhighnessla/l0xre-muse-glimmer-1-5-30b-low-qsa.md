# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-Low-QSA es una cuantización GGUF de la serie L0xRE-NEXT (versión v0.3.2 / V3) del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA. Se trata de un paquete optimizado para hardware de gama 12 GB que combina un tronco (trunk) cuantizado a 1/8 bits por peso mediante STQ ESCHA versión 2 con un draft especulativo DFlash2 en INT4-Q4_K y un proyector de visión bajo demanda. El artefacto objetivo principal (`L0xRE-Muse-Glimmer-1.5-30B-V3-Low-QSA.gguf`) ocupa 10.754.622.272 bytes (unos 10,02 GiB), de los cuales 8,99 GiB corresponden a trunk y cabeza en GPU y 1,03 GiB al `token_embd.weight` en CPU.

El modelo está diseñado para servir conversaciones con ventanas de contexto declaradas de 512k tokens sobre GPUs de 12 GB o superiores, soportando fanout en hardware limitado (RTX 3060 12 GB con `--fanout 4`) y un fanout por defecto de 16 slots en GPUs de 24 GB o más. Su relevancia actual radica en que permite ejecutar un modelo nominal de 30B en un perfil de memoria de 12 GB sin degradar la paridad de perplejidad frente a BF16 (PPL WikiText-2 de 8,5610 y delta exacto de 0,0120 en el runtime C++), además de incluir verificación anti-bucle que reporta 36 de 36 ejecuciones limpias y 0 bucles.

La ficha se basa exclusivamente en los metadatos y la model card publicados en el Hub, que no documentan datos de benchmark estándar (MMLU, HumanEval, GSM8K) ni el origen exacto del modelo base Muse Glimmer 1.5 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete describe tronco ESCHA STQ con cabeza de salida y draft especulativo DFlash2; el modelo base no se detalla) |
| Parametros totales | 7.041.373.709 según metadatos del Hub (el nombre comercial indica 30B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 512k tokens (etiqueta `512k-context`; validado con needle de chat de 17.243 tokens) |
| Tipos de cuantizacion | GGUF con tronco ESCHA STQ PAIR1-W18/W16 a 1/8 bpw (media de tronco 2,6491 bpw), draft DFlash2 INT4-Q4_K, `conv_proj` en Q8_0, proyector de visión INT4 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (artefactos separados para modelo objetivo, draft, cabeza del draft y proyector de visión) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una cuantización del Muse Glimmer 1.5 30B empaquetada para el runtime L0xRE-NEXT v0.3.2 (V3). El tronco emplea cuantización ESCHA STQ con versión 2 y perfiles PAIR1-W18/W16 a 1/8 bits por peso (bpw), con una media de tronco de 2,6491 bpw, mientras que el `token_embd.weight` (1,03 GiB) se descarga en CPU y el resto del tronco y la cabeza ocupan 8,99 GiB en GPU. La arquitectura del modelo base (tipo de atención, composición de capas, si es MoE o denso) no se documenta en la información disponible.

El paquete incluye decodificación especulativa mediante un draft DFlash2 en INT4-Q4_K con `n_max=7` y árboles de draft de cuatro ramas, además de una cabeza de draft compacta de 65 MB. También incorpora un proyector de visión INT4 bajo demanda (1.664.293.760 bytes) para capacidades multimodales. La model card reporta verificaciones de calidad: paridad Stage-5 frente a BF16 con KLD medio de 0,04771 y Top-1 del 91,69% en WikiText-2 (65K), KLD de 0,03042 y Top-1 del 94,44% en el conjunto mixto, y una verificación anti-bucle de 36/36 sin bucles. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generación de texto y modo conversacional (etiqueta `conversational` en el Hub).
- Ventana de contexto extensa declarada de 512k tokens, con prueba needle superada en 17.243 tokens en modo chat y en modo raw.
- Decodificación especulativa con DFlash2, árboles de cuatro ramas y `n_max=7` para acelerar la generación.
- Capacidades multimodales bajo demanda mediante un proyector de visión INT4 separado (verificación de humo de visión superada).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Verificación anti-bucle integrada en el runtime, con recibos `loop_gate_v3_low.json`.
- No se documenta soporte explícito de tool calling, agentes o un modo de razonamiento dedicado en la información disponible.

## Casos de uso

- Ejecución local de un modelo nominal de 30B en GPU de 12 GB: el perfil `glimmer-low` está pensado para GPUs de 12 GB o más, con soporte de `--fanout 4` en una RTX 3060 12 GB, lo que permite desplegar el modelo en estaciones de trabajo modestas.
- Servicio de chat con contexto muy largo: la etiqueta `512k-context` y la prueba needle de 17.243 tokens lo hacen adecuado para conversaciones o análisis de documentos extensos donde se requiere retener información a lo largo de muchas vueltas.
- Atención al cliente automatizada con historial prolongado: combina contexto amplio, modo conversacional y una huella de memoria de 10,02 GiB, factible en servidores de 24 GB con `fanout` por defecto de 16 slots.
- Análisis de documentos con imágenes: el proyector de visión INT4 bajo demanda permite añadir capacidades multimodales sin cargar siempre el módulo, útil en pipelines que mezclan texto y capturas o escaneos.
- Inferencia en entornos con presupuesto de memoria ajustado: la descarga del `token_embd.weight` a CPU (1,03 GiB) y el tronco ESCHA a 1/8 bpw reducen el consumo de VRAM, adecuado para prototipos y entornos de desarrollo.
- Despliegue con fanout multiusuario en GPUs de 24 GB o superiores: el perfil permite servir hasta 16 slots por defecto, orientado a despliegues de baja concurrencia con buena relación memoria/latencia.
- Integración en aplicaciones de generación acelerada: el draft DFlash2 y los árboles de cuatro ramas permiten aprovechar decodificación especulativa en pipelines sensibles a latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de paridad de cuantización y verificación:

| Metrica | Valor |
|---|---|
| WikiText-2 65K KLD medio (vs BF16) | 0,04771 (-14,4% vs V2) |
| WikiText-2 65K Top-1 | 91,69% (V2: 90,89%) |
| WikiText-2 65K PPL | 8,5610 (V2: 8,6253) |
| Mixed 65K KLD medio | 0,03042 (-27,0% vs V2) |
| Mixed 65K Top-1 | 94,44% (V2: 93,67%) |
| Mixed 65K PPL | 3,9813 |
| Paridad PPL runtime C++ (32x2048) | 8,5490 (delta 0,0120; top1 0,5625) |
| Verificación anti-bucle | 36/36 limpias, 0 bucles |
| Needle chat 17.243 tokens | PASS |
| Needle raw | PASS |
| Smoke de visión | PASS |

No hay comparación con modelos similares en la model card.

## Requisitos de hardware

- Huella declarada: 10,02 GiB totales, con 8,99 GiB en GPU (tronco y cabeza) y 1,03 GiB en CPU (`token_embd.weight`).
- GPUs objetivo: 12 GB o superiores según el perfil `glimmer-low`; en RTX 3060 12 GB se indica `--fanout 4`.
- En GPUs de 24 GB o más se habilita un fanout por defecto de 16 slots.
- Opciones de despliegue: runtime L0xRE-NEXT v0.3.2+ (requerido para la versión V3), con artefactos GGUF; no se documenta compatibilidad con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa DFlash2 con `n_max=7` y árboles de cuatro ramas, pero no aporta cifras de rendimiento.
- Verificación de integridad: comprobar los digests contra `SHA256SUMS` antes de cargar los artefactos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los únicos puntos de comparación internos son las versiones anteriores del propio paquete:

| Version | Tamaño del GGUF objetivo | Estado |
|---|---|---|
| V3 (`L0xRE-Muse-Glimmer-1.5-30B-V3-Low-QSA.gguf`) | 10.754.622.272 bytes | Actual, requiere L0xRE-NEXT v0.3.2+ |
| V2 (`...-V2-Low-QSA.gguf`) | 10.749.190.912 bytes | Retenida para v0.3.0–v0.3.1 |
| V1 (`...-Low-QSA.gguf`) | 10.581.017.056 bytes | Retenida para v0.2.0–v0.2.3 |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos concretos, por lo que debe revisarse el archivo de licencia antes de cualquier uso comercial.
- Discrepancia entre el nombre comercial (30B) y el recuento de parámetros del Hub (7.041.373.709); conviene verificar el modelo base real antes de asumir tamaño o capacidades.
- La arquitectura del modelo base, los datos de entrenamiento y los idiomas soportados no están documentados, lo que dificulta evaluar sesgos y cobertura lingüística.
- La cuantización a 1/8 bpw (media de tronco 2,6491 bpw) introduce pérdida respecto a BF16; la model card reporta KLD medio de 0,04771 en WikiText-2 y Top-1 del 91,69%, por lo que puede haber degradación en tareas sensibles a precisión.
- Riesgo de alucinación presente como en cualquier modelo generativo; la verificación anti-bucle de 36/36 no garantiza ausencia de otros modos de fallo.
- El paquete depende estrictamente del runtime L0xRE-NEXT v0.3.2+ para la V3; los artefactos V1 y V2 son necesarios para versiones anteriores del runtime, lo que complica la portabilidad.
- Las pruebas de contexto se validaron con un needle de 17.243 tokens, muy por debajo de la ventana declarada de 512k; no hay evidencia publicada de rendimiento real en ventanas de cientos de miles de tokens.
- Los módulos de visión y de draft requieren artefactos adicionales y el proyector de visión se carga bajo demanda, lo que puede introducir latencia en la primera invocación multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-Low-QSA
- Notas de versión y descargas del runtime: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.3.2
