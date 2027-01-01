# skypro1111/liltts-nano

## Resumen

`liltts-nano` (version v7.4 Dual-Band) es un modelo de sintesis de voz (text-to-speech) en ucraniano desarrollado por el usuario de Hugging Face skypro1111. Su rasgo diferencial es el tamano: 1.970.350 parametros totales (1,01 MB empaquetados en int4) incluyendo el vocoder de 24 kHz, lo que permite ejecutar inferencia 100% local en navegador mediante un motor propio en C99 compilado a WebAssembly SIMD de 67 KB, sin ONNX Runtime ni llamadas a servidor. El modelo esta disenado para generar voz femenina (voz `Siren`) con 12 emociones, mezcla continua de emociones, enfasis logico manual y automatico, acentos lexicos y risas escritas.

El problema que resuelve es la sintesis de voz expresiva en ucraniano en entornos con recursos minimos: navegadores moviles, navegadores integrados de aplicaciones de mensajeria o paginas HTML completamente offline. La relevancia actual esta en su combinacion de tamano extremo (1 MB) con caracteristicas habitualmente reservadas a modelos mucho mayores (control emocional, prosodia, vocoder de banda dual sin iSTFT ni ConvTranspose1d). No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo no dispone de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS end-to-end con encoder Transformer (4 bloques RoPE, D=128, 4 cabezas, FF=256), predictor de duracion, flujo de pitch/VUV con bloques Shuffle-ConvNeXt dilatados, pila acustica mel de 80 bandas con 6 bloques Shuffle-ConvNeXt dilatados (D=192, H=384) y vocoder de banda dual (low-band 0-4,8 kHz + high-band 4,8-12 kHz) sin iSTFT ni ConvTranspose1d |
| Parametros totales | 1.970.350 (incluye vocoder de 24 kHz) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo TTS por frase) |
| Tipos de cuantizacion | int4 empaquetado (pesos en nibbles) con escalas fp16; ONNX con ops int8 (opset 17); checkpoint PyTorch completo de ~15 MB |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | MIT (pesos); Apache-2.0 (codigo fuente y motor WASM) |
| Formato de pesos | `.pt` (PyTorch EMA), `.bin` (pesos empaquetados int4 para WASM), `.onnx` (encoder y decoder) |

## Arquitectura y entrenamiento

El modelo se organiza en cinco componentes encadenados. El encoder de texto integra 4 bloques Transformer no compartidos con RoPE, dimension 128, 4 cabezas y feed-forward de 256, con modulacion FiLM de emocion y un mecanismo `focus_regions` de tres vias para el enfasis logico; ocupa aproximadamente 302 KB empaquetado en int4. El predictor de duracion trabaja a 93,75 fps (HOP=256) con FiLM de emocion (14 KB). El flujo de pitch y VUV usa 3 bloques Shuffle-ConvNeXt dilatados no compartidos con 4 pasos de Euler y CFG emocional (92 KB). La pila acustica mel produce 80 bandas mediante 6 bloques Shuffle-ConvNeXt dilatados (340 KB). El vocoder de banda dual (286 KB) separa el rango 0-4,8 kHz (upsampling 4x con convolucion int4 k=9, activaciones Snake1d y SiLU, filtro FIR Kaiser de 31 taps) del rango 4,8-12 kHz, modelado con conformador de ruido blanco estocastico a 24 kHz y filtro FIR Kaiser complementario exacto (`H_lp + H_hp ≡ 1.0`). No emplea iSTFT ni ConvTranspose1d en ningun punto.

El modelo dispone de un vocabulario de 80 tokens IPA, 12 estilos emocionales y estadisticas F0 configuradas en `config.json`. Se entrenó sobre el dataset `skypro1111/ukrainian_emotional_dataset`, aunque la informacion disponible no detalla el numero de horas, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican tecnicas de decodificacion especulativa ni atencion lineal. El pipeline de sintesis admite etiquetas de velocidad por palabra (`[speed=0.7]...[/speed]`), acentos lexicos y enfasis explicito con asteriscos.

## Capacidades

- Sintesis de voz en ucraniano con voz femenina (`Siren`) a 24 kHz y calidad expresiva.
- 12 emociones seleccionables: `neutral`, `happy`, `excited`, `laughing`, `surprised`, `curious`, `thoughtful`, `sad`, `annoyed`, `angry`, `shouting`, `sarcastic` y `whispers`.
- Mezcla continua de emociones mediante pesos lineales positivos y negativos (por ejemplo `happy:0.7,excited:0.7`).
- Enfasis logico automatico (`AutoFocus`) y manual mediante marcado `*palabra*`.
- Control de acento lexico con la marca `´` para desambiguar homografos.
- Control de velocidad por palabra con etiquetas `[speed=...]`.
- Risas escritas en el texto (`ха-ха-ха`) sintetizadas de forma natural.
- Ejecucion 100% local: motor WASM SIMD (`v128`) de 67 KB, sin ONNX Runtime y sin llamadas a servidor; funcionamiento offline mediante archivos HTML autocontenidos.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni capacidad multilingue fuera del ucraniano.

## Casos de uso

- Lectura de noticias o articulos en ucraniano en el navegador: el modelo puede integrarse en una extension o pagina web que convierta texto en audio mediante el motor WASM, sin enviar contenido a servidores externos y funcionando en moviles.
- Accesibilidad para personas con discapacidad visual: generacion de audio en tiempo real desde paginas HTML completamente offline (`liltts-nano-wasm-full.html` incluye diccionario de acentos automatico), util en entornos sin conectividad.
- Aplicaciones de mensajeria con navegador integrado: el tamano de 1,08 MB de pesos y el motor de 67 KB permiten cargar el modelo dentro de navegadores in-app (por ejemplo Telegram) con latencia reducida (aproximadamente 11x tiempo real).
- Generacion de audiolibros cortos o cuentos con interpretacion emocional: las 12 emociones y la mezcla continua permiten narrar dialogos diferenciados y dar enfasis a frases clave mediante `*palabra*`.
- Prototipado de asistentes conversacionales en ucraniano: la sintesis local y el control de emociones facilitan pruebas de UX en entornos de desarrollo sin depender de APIs de terceros.
- Sistemas de aviso y notificacion en dispositivos con recursos limitados (Raspberry Pi, navegadores moviles): el consumo de memoria es minimo gracias a la cuantizacion int4 y al vocoder sin iSTFT.
- Investigacion comparativa sobre TTS de bajos recursos: el modelo sirve como referencia reproducible de arquitecturas TTS ultracompactas con codigo Apache-2.0 y pesos MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en modo WASM int4 (pesos de 1,08 MB); el checkpoint PyTorch completo ocupa aproximadamente 15 MB.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU mediante WebAssembly SIMD.
- Compatibilidad con GPU de consumo: si, aunque no es necesario; la inferencia se ejecuta en CPU y navegador.
- Opciones de despliegue: motor WASM SIMD propio (67 KB, sin ONNX Runtime), archivos ONNX (encoder y decoder), CLI en Python (`liltts-nano speak`) y paquetes HTML offline (`liltts-nano-wasm-lite.html` de 1,61 MB y `liltts-nano-wasm-full.html` de 8,42 MB).
- Latencia y throughput estimados: aproximadamente 11x tiempo real en el motor WASM SIMD, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `liltts-nano` v7.4 | 1,97 M (1,01 MB int4) | Ucraniano, por frase | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face, GitHub, HF Space |
| `liltts` v2 (hermano) | 16,8 M, 2 voces | Ucraniano, por frase | no disponible en la informacion | Hugging Face |
| Modelos TTS de navegador basados en ONNX Runtime | no disponible | Multilingue | Variable | Web/Python |
| Modelos TTS comerciales (Edge TTS, etc.) | no disponible | Multilingue | Propietaria | API en linea |

La comparativa con modelos de terceros no dispone de datos verificables en la informacion proporcionada; el principal punto de referencia es el hermano `liltts` v2, de mayor tamano y con dos voces, frente a la variante `nano` de una sola voz y 1,97 M de parametros.

## Limitaciones y advertencias

- Solo soporta ucraniano; no hay capacidades multilingues documentadas.
- Una unica voz (`Siren`, femenina); no se documenta control de genero o de hablante.
- Sesgos conocidos: no se documentan sesgos en la informacion disponible, pero al entrenar sobre un dataset emocional especifico pueden aparecer sesgos de estilo y prosodia.
- Riesgo de alucinacion: el modelo es TTS y no genera texto, pero puede producir prosodia o acentos incorrectos si el texto no incluye marcas de acento o el diccionario automatico no esta cargado.
- Restricciones de licencia: pesos bajo MIT y codigo bajo Apache-2.0 permiten uso comercial, siempre que se respeten las condiciones de atribucion de ambas licencias.
- El modelo no dispone de benchmarks publicados; la evaluacion subjetiva de calidad y naturalidad queda en manos del usuario.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El checkpoint PyTorch (`liltts-nano.pt`) ocupa unos 15 MB, muy superior a los 1 MB del paquete int4; para entornos con memoria critica debe usarse la version WASM o ONNX.
- La ejecucion en navegador depende de soporte de WebAssembly SIMD (`v128`), no disponible en navegadores muy antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/liltts-nano
- Codigo y motor WASM (GitHub): https://github.com/skypro1111/liltts-nano
- Demo en vivo (HF Space): https://huggingface.co/spaces/skypro1111/liltts-nano
- Modelo hermano `liltts` v2: https://huggingface.co/skypro1111/liltts
- Dataset de entrenamiento: https://huggingface.co/datasets/skypro1111/ukrainian_emotional_dataset
- Licencia del codigo (Apache-2.0): https://github.com/skypro1111/liltts-nano/blob/main/LICENSE
