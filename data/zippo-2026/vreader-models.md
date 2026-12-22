# zippo-2026/vreader-models

## Resumen

V-Reader models es un repositorio de modelos de síntesis de voz (text-to-speech) en formato ONNX publicado por el usuario zippo-2026, pensado para ser utilizado por la aplicación V-Reader. No es un modelo entrenado desde cero: se trata de una redistribución empaquetada de modelos existentes de la familia Kokoro y Bambu Breeze, reorganizados por idioma de lectura en carpetas independientes (`vi/`, `en/`, `zh/`).

El repositorio cubre tres idiomas (vietnamita, inglés y chino) y combina dos bases distintas: Bambu Breeze v1.1 para vietnamita y Kokoro-82M (v1.0 para inglés, v1.1-zh para chino) para los otros dos. La rama vietnamita incorpora cuantización int8 en pesos MatMul, Gemm y LSTM, con pesos movidos a ficheros `.data` externos y estilos de voz almacenados como `.npy`. El tamaño total del repositorio es de 0,9 GB.

Su relevancia es práctica: ofrece un paquete listo para desplegar en aplicaciones de lectura en voz alta con licencia Apache 2.0, aunque no aporta innovación técnica propia ni datos de evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos TTS de la familia Kokoro / Bambu Breeze; la model card no detalla la arquitectura) |
| Parámetros totales | No disponible (Kokoro-82M indica 82M en su nombre; Bambu Breeze no especifica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 en pesos MatMul, Gemm y LSTM (solo rama `vi/`); resto en el formato original del export ONNX |
| Idiomas soportados | vietnamita (`vi`), inglés (`en`), chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con ficheros `.data` externos; estilos de voz en `.npy` (rama `vi/`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio. Según la model card, redistribuye artefactos ONNX de terceros bajo Apache 2.0, manteniendo los derechos de los autores originales. La carpeta `vi/` deriva de Bambu Breeze v1.1 de Achilles822, con cuantización int8 aplicada a los pesos MatMul, Gemm y LSTM, pesos externalizados a ficheros `.data` y estilos de voz guardados como `.npy`. Las carpetas `en/` y `zh/` derivan de Kokoro-82M v1.0 y Kokoro-82M v1.1-zh de hexgrad, con export ONNX de onnx-community (revisiones dd4401a y 6cc0f0d respectivamente), donde el único cambio declarado es el movimiento de pesos a un fichero `.data` externo.

Además, las carpetas `en/fallback/` y `zh/fallback/` contienen el modelo `graphemes_to_phonemes_en_us` de PeterReid sin modificaciones, utilizado como respaldo para la conversión de grafemas a fonemas. No se proporcionan datos sobre corpus de entrenamiento, número de tokens, técnicas de alineación ni procesos de ajuste (RLHF/DPO). Tampoco se documentan innovaciones técnicas propias más allá del empaquetado y la cuantización int8 de la rama vietnamita.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita, inglés y chino.
- Conversión de grafemas a fonemas para inglés y chino mediante modelos de respaldo incluidos en `en/fallback/` y `zh/fallback/`.
- Soporte de estilos de voz mediante ficheros `.npy` en la rama vietnamita.
- Ejecución en formato ONNX, compatible con runtimes de inferencia ONNX (ONNX Runtime, etc.).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura en voz alta en aplicaciones móviles o de escritorio: el paquete está organizado por idioma (`vi/`, `en/`, `zh/`), lo que permite seleccionar la carpeta correspondiente según la configuración del usuario y cargar el modelo ONNX directamente en el runtime.
- Aplicaciones de accesibilidad para personas con discapacidad visual: la integración ONNX permite ejecutar la síntesis en local sin depender de servicios en la nube, reduciendo latencia y coste por petición.
- Aprendizaje de idiomas: al cubrir vietnamita, inglés y chino con modelos separados, se puede usar para practicar pronunciación o lectura guiada en cada uno de esos idiomas.
- Generación de audiolibros o contenido narrado en inglés y chino: Kokoro-82M es un modelo compacto (82M parámetros) adecuado para síntesis de voz de calidad razonable en entornos con recursos limitados.
- Integración en pipelines de lectura de documentos: el formato ONNX con pesos externalizados facilita el despliegue en entornos de producción con ONNX Runtime, incluyendo servidores sin GPU.
- Prototipado de asistentes de voz multilingües: la estructura por carpetas y la licencia Apache 2.0 permiten reutilizar el paquete en proyectos comerciales o de investigación sin restricciones adicionales.
- Aplicaciones de lectura infantil o educativa en vietnamita: la rama `vi/` con cuantización int8 reduce el tamaño en disco y memoria, lo que facilita su distribución en dispositivos con almacenamiento limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB en disco y los modelos Kokoro-82M son compactos, por lo que es razonable esperar un consumo de memoria bajo (inferior a 1 GB en la mayoría de configuraciones), aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Al ser modelos ONNX de tamaño reducido, deberían funcionar en CPU y en GPUs consumer (por ejemplo, RTX 3060 o superiores), pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 82M parámetros de Kokoro y la cuantización int8 de la rama vietnamita; sin cifras verificadas.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos TTS ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-Reader models (este repo) | No disponible (Kokoro-82M en `en/` y `zh/`) | vi, en, zh | ONNX | Apache 2.0 | Hugging Face |
| Kokoro-82M (hexgrad) | 82M | en (principalmente) | Safetensors / ONNX | Apache 2.0 | Hugging Face |
| Kokoro-82M v1.1-zh (hexgrad) | 82M | zh | Safetensors / ONNX | Apache 2.0 | Hugging Face |
| Bambu Breeze v1.1 (Achilles822) | No disponible | vi | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos de origen citados en la model card; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo original: el repositorio redistribuye artefactos de terceros y no documenta mejoras de calidad sobre los modelos de origen.
- La cuantización int8 de la rama vietnamita puede degradar la calidad de la síntesis respecto al modelo original; no se publican métricas que lo cuantifiquen.
- No hay resultados de benchmarks ni evaluaciones subjetivas (MOS) publicados.
- Solo cubre tres idiomas (vietnamita, inglés y chino); no hay soporte para castellano ni otros idiomas.
- La model card no detalla sesgos, riesgos de alucinación (poco aplicables a TTS, pero sí posibles errores de pronunciación) ni limitaciones de contexto.
- Aunque la licencia declarada es Apache 2.0, los autores originales mantienen sus derechos; conviene verificar las licencias de los modelos de origen (Bambu Breeze y Kokoro-82M) antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta el proceso de exportación ONNX ni la compatibilidad con versiones concretas de ONNX Runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zippo-2026/vreader-models
- Bambu Breeze v1.1 (Achilles822): https://huggingface.co/Achilles822/bambu-breeze
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Kokoro-82M v1.1-zh (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- graphemes_to_phonemes_en_us (PeterReid): https://huggingface.co/PeterReid/graphemes_to_phonemes_en_us
