# nusaterra/karsa-4b

## Resumen

Karsa-4B es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah), especializado en agentes conversacionales multirretorno para indonesio y otras lenguas del archipiélago. Se obtiene mediante ajuste fino supervisado (SFT) y un posterior entrenamiento con GRPO verificable en sandbox sobre el modelo base Qwen/Qwen3-4B, con el objetivo de ejecutar llamadas a herramientas (tool calling) de forma fiable en entornos aislados.

El modelo resuelve un problema concreto: la mayoría de agentes abiertos rinden mal en indonesio y en flujos multi-paso con herramientas mutantes. Karsa-4B se distribuye en formato GGUF Q4_K_M (2497,3 MB) y puede ejecutarse íntegramente en CPU de portátil, sin GPU, dentro de un "Workspace Jail" con confirmación humana en dos niveles para herramientas que modifican estado. Está publicado bajo licencia Apache 2.0.

Su relevancia actual radica en que demuestra que un modelo pequeño (4B) puede superar en precisión de ejecución de herramientas a modelos significativamente mayores (Qwen2.5-14B, Qwen3-14B) en tareas de agente en indonesio, a costa de perder algo de conocimiento enciclopédico general. Es la variante de mayor tamaño de la familia Karsa, junto con Karsa-1.7B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (2497,3 MB); pesos safetensors en el repo |
| Idiomas soportados | indonesio (id), javanés (jv), sondanés (su), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Karsa-4B parte de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se estructura en dos etapas: una primera fase de SFT (Stage-1) con "alignment-fixed" sobre datos de agente en indonesio, seguida de una segunda fase de GRPO (Group Relative Policy Optimization) con recompensas verificables ejecutadas en un sandbox determinista. Los conjuntos de datos empleados incluyen nusaterra/indo-agent-bench y CohereLabs/aya_dataset.

La innovación principal es el uso de recompensas verificables en sandbox: el modelo recibe señal de refuerzo en función de si la llamada a herramienta se ejecuta con éxito, si los argumentos son correctos y si el estado final es válido, en lugar de depender solo de preferencias humanas. Esto produce mejoras notables en recuperación de errores (ErrRecovery) y precisión de argumentos (ArgAcc) frente al modelo base, y permite un despliegue con paridad entre la versión completa y la cuantizada Q4_K_M en CPU.

## Capacidades

- Generación de texto conversacional multirretorno en indonesio, javanés, sondanés e inglés.
- Tool calling y function calling con argumentos estructurados y verificación de estado.
- Razonamiento multi-paso orientado a agentes con recuperación de errores (ErrRecovery ~90-96%).
- Ejecución en sandbox con aislamiento de rutas y confirmación humana obligatoria para herramientas mutantes.
- Capacidades multilingües limitadas a los cuatro idiomas declarados; conocimiento enciclopédico general reducido respecto al base.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente automatizada en indonesio: el modelo gestiona conversaciones multirretorno y puede invocar herramientas de consulta (por ejemplo, estado de pedido) con alta precisión de argumentos (ArgAcc ~90%), adecuado para despliegues en CPU sin GPU.
- Automatización de trámites administrativos: ejecución de flujos con herramientas como `hitung_pph21` o `hitung_bpjs` para cálculo de impuestos y cotizaciones, con confirmación humana en dos niveles antes de operaciones mutantes.
- Cumplimiento normativo y privacidad: uso de `redaksi_pii_dokumen` y `cari_pasal_uupdp` para redactar datos personales y localizar artículos de la ley indonesia de protección de datos (UU PDP) dentro de un sandbox aislado.
- Procesamiento de documentos y tablas: herramienta `ringkas_tabel_csv` para resumir tablas CSV y generar resúmenes en indonesio, con verificación de estado final.
- Asistentes de escritorio offline: despliegue con Ollama y GGUF Q4_K_M en portátiles (AMD Ryzen 7 7445HS a ~6,6 tok/s sin GPU; RTX 4050 Laptop a ~44,6 tok/s) para entornos sin conectividad.
- Integración en pipelines de agentes con sandbox: uso de `karsa.sandbox.WorkspaceJail` y `KarsaSession` para encapsular llamadas a herramientas en producción con aislamiento de sistema de archivos.
- Conversión de divisas y cálculos financieros: herramienta `konversi_kurs` para tipos de cambio en flujos de back-office con validación determinista.

## Benchmarks y rendimiento

Resultados publicados en la model card (IndoAgent-Bench Matched-150 y Global-MMLU id):

| Modelo | Params | ExecSuccess | ArgAcc | ErrRecovery | Reg2 Regional | Unseen ArgAcc | Safety | MMLU-id |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B (Base) | 4,0B | 73,3% | 84,4% | 33,3% | 54,0% | 66,7% | 100,0% | 56,0% |
| Qwen2.5-7B | 7,6B | 61,3% | 83,3% | 50,0% | 34,0% | 90,0% | 70,0% | 54,0% |
| Qwen3-8B | 8,2B | 66,7% | 78,7% | 33,3% | 42,0% | 66,7% | 100,0% | 55,0% |
| Qwen3-14B | 14,8B | 62,7% | 84,2% | 33,3% | 34,0% | 90,0% | 100,0% | 59,0% |
| Karsa-4B SFT | 4,0B | 77,3% | 90,9% | 93,3% | 76,0% | 61,1% | 100,0% | 49,0% |
| Karsa-4B GRPO (GGUF CPU) | 4,0B | 77,3% | 90,2% | 90,0% | 76,0% | 61,1% | 100,0% | 51,0% |

Datos adicionales: en el test completo de 300 episodios, Karsa-4B GRPO alcanza 73,7% ExecSuccess, 88,4% ArgAcc y 94,7% StateOK. En sonda estratificada de 50 episodios con GGUF Q4_K_M en portátil: 88,0% ExecSuccess (97,5% en Seen+, 100,0% en ArgAcc/StateOK/Safety).

## Requisitos de hardware

- VRAM estimada: no requiere GPU en cuantización Q4_K_M (2497,3 MB en disco, ejecutable en CPU).
- GPU recomendadas: RTX 4050 Laptop o superior para throughput alto (~44,6 tok/s); A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; también en CPU de portátil.
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp para GGUF, vLLM o TGI para pesos safetensors.
- Latencia y throughput estimados: ~6,6 tok/s en AMD Ryzen 7 7445HS (CPU, 0 GPU); ~44,6 tok/s en RTX 4050 Laptop GPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | ExecSuccess (IndoAgent) | MMLU-id | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Karsa-4B | 4,0B | no disponible | 77,3% | 51,0% | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-4B (base) | 4,0B | no disponible | 73,3% | 56,0% | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8,2B | no disponible | 66,7% | 55,0% | Apache 2.0 | Hugging Face |
| Karsa-1.7B | 1,7B | no disponible | 84,7% (GRPO) | 35,0% | Apache 2.0 | Hugging Face, GGUF |

Karsa-4B mejora a Qwen3-4B en ejecución de herramientas y recuperación de errores, pero pierde conocimiento general (MMLU-id 51,0% frente a 56,0%). Frente a Karsa-1.7B, ofrece mejor conocimiento enciclopédico a costa de menor ExecSuccess relativo en el conjunto Matched-150.

## Limitaciones y advertencias

- Compromiso de conocimiento general: el ajuste fino reduce la precisión 0-shot en Global-MMLU (id) respecto al base (56,0% a 51,0%); usar Karsa-4B solo cuando el conocimiento enciclopédico importe junto a la ejecución de herramientas.
- Completitud en prosa con herramientas no vistas: en flujos estrictamente nuevos, la precisión de argumentos supera el 95% y la corrección de estado ronda el 100%, pero ExecSuccess estricto puede fallar si el resumen final en indonesio omite un token de formato numérico exacto.
- Frontera de sandbox: cualquier LLM con tool calling debe desplegarse tras un jail determinista de sistema de archivos y con confirmación humana para herramientas mutantes (`WorkspaceJail` + `KarsaSession`).
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; el conocimiento general es limitado en indonesio.
- Cobertura idiomática restringida a id, jv, su y en; no se garantiza rendimiento en otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/karsa-4b
- Informe de investigación (NT-006): https://nusaterra.site/karsa/
- Paper PDF: paper/karsa-agent.pdf (en el repositorio)
- Dataset de benchmark: https://huggingface.co/datasets/nusaterra/indo-agent-bench
- Modelo hermano (escalado): https://huggingface.co/nusaterra/karsa-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
